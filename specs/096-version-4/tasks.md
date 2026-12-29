# Tasks for Version 4: native implementations of forms, lattices and research computations [dzackgarza/lean-cas-dsl-leaves#20](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/20)
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `096-version-4`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v4.2: Evaluate a pairing with its specified value module and compute both adjoint maps
Deliverable: A caller can run `031.left-adjoint-map` (For matrix G on R^n acting by b(x,y) = xᵀGy, λ(x) is the functional xᵀG) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate a pairing with its specified value module and compute both adjoint maps”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/031.left-adjoint-map`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U01: T40001
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40001 id = "T40001"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40002", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40003", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.2. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.2. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40002 uses T40002; T40003 uses T40002, T40003; T40004 uses T40003."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40001 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U02: T40002
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40002 id = "T40002"
    order = 1
    prerequisites = ["T40001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate a pairing with its specified value module and compute both adjoint maps (`031.formed`). Role: leaf. Items: `031.formed` (own algorithm), `031.hom` (own algorithm), `031.isomorphism` (own algorithm), `031.value-only` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U03: T40003
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40003 id = "T40003"
    order = 2
    prerequisites = ["T40001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate a pairing with its specified value module and compute both adjoint maps (`031.left-adjoint-map`). Role: leaf. Items: `031.zero-form` (own algorithm), `031.free-form` (own algorithm), `031.pairing` (Sage: FreeModuleElement.inner_product), `031.left-adjoint-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py` and `backends/sage_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U04: T40004
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40004 id = "T40004"
    order = 3
    prerequisites = ["T40001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate a pairing with its specified value module and compute both adjoint maps (`031.transpose`). Role: leaf. Items: `031.transpose` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.400: Recover the radical and test perfection of a pairing after base change
Deliverable: A caller can run `031.left-radical` (For [[0,1],[0,0]] on ℤ²: rad_L = ℤe2, rad_R = ℤe1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the radical and test perfection of a pairing after base change”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/031.left-radical`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `031.perfect` ((ℤ,ℤ,xy) is perfect). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U134: T49010
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49010 id = "T49010"
    order = 4
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49001", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.400. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.400. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49001 uses T40004; T40005 uses T40004, T40005."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49010 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U125: T49001
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T49001 id = "T49001"
    order = 5
    prerequisites = ["T49010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the radical and test perfection of a pairing after base change (`031.left-radical`). Role: leaf. Items: `031.left-radical` (own algorithm), `031.left-defect` (own algorithm), `031.nondegenerate` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U05: T40005
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40005 id = "T40005"
    order = 6
    prerequisites = ["T49010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the radical and test perfection of a pairing after base change (`031.perfect`). Role: leaf. Items: `031.perfect` (own algorithm), `031.change-value` (own algorithm), `031.base-change` (own algorithm), `031.limit` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.3: Construct kernels and cokernels of bilinear maps with variable and fixed values
Deliverable: A caller can run `031.cokernel` (For (2·,4·): (ℤ,ℤ,xy) → (ℤ,ℤ,xy), N = 4ℤ+2ℤ = 2ℤ and the cokernel is (ℤ/2,ℤ/2,xy)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct kernels and cokernels of bilinear maps with variable and fixed values”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/031.cokernel`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `032.form` (On ℤ² with W = ℤ the forms are a free module of rank 4). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U06: T40006
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40006 id = "T40006"
    order = 7
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40005", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40006", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.3. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.3. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40007 uses T40008; T40008 uses T40009."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40006 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U07: T40007
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T40007 id = "T40007"
    order = 8
    prerequisites = ["T40006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct kernels and cokernels of bilinear maps with variable and fixed values (`031.cokernel`). Role: leaf. Items: `031.colimit` (own algorithm), `031.cokernel` (own algorithm), `031.tensor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U08: T40008
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T40008 id = "T40008"
    order = 9
    prerequisites = ["T40006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct kernels and cokernels of bilinear maps with variable and fixed values (`032.form`). Role: leaf. Items: `032.form` (Sage: FreeQuadraticModule), `032.hom` (own algorithm), `032.restriction` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.401: Recover an orthogonal complement and test whether it splits off a perfect form
Deliverable: A caller can run `032.orthogonal-complement` (In (ℤ²,dot), (ℤ(1,1))^⊥ = ℤ(1,−1)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover an orthogonal complement and test whether it splits off a perfect form”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/032.orthogonal-complement`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U135: T49011
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49011 id = "T49011"
    order = 10
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49002", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40007", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.401. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.401. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49002 uses T49001; T40009 uses T49001, T40011; T40010 uses T40011."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49011 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U126: T49002
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T49002 id = "T49002"
    order = 11
    prerequisites = ["T49011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover an orthogonal complement and test whether it splits off a perfect form (`032.symmetric`). Role: leaf. Items: `032.symmetric` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U09: T40009
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40009 id = "T40009"
    order = 12
    prerequisites = ["T49011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover an orthogonal complement and test whether it splits off a perfect form (`032.alternating`). Role: leaf. Items: `032.alternating` (own algorithm), `032.reflexive` (own algorithm), `032.orthogonal-sum` (Sage: QuadraticForm.__add__), `032.rational-diagonal` (Sage: DiagonalQuadraticForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/sage_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U10: T40010
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40010 id = "T40010"
    order = 13
    prerequisites = ["T49011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover an orthogonal complement and test whether it splits off a perfect form (`032.orthogonal-complement`). Role: leaf. Items: `032.orthogonal-complement` (Sage: FreeQuadraticModule_integer_symmetric.orthogonal_complement), `032.change-value` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.4: Descend a pulled-back form to a quotient and compute its isotropic reduction
Deliverable: A caller can run `032.quotient-descent` (diag(1,0)/ℤe_2 ≅ ⟨1⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Descend a pulled-back form to a quotient and compute its isotropic reduction”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/032.quotient-descent`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U11: T40011
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40011 id = "T40011"
    order = 14
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40009", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.4. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.4. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40012 uses T40014, T40015; T40013 uses T40015."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40011 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U12: T40012
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40012 id = "T40012"
    order = 15
    prerequisites = ["T40011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to descend a pulled-back form to a quotient and compute its isotropic reduction (`032.quotient-descent`). Role: leaf. Items: `032.base-change` (Sage: QuadraticForm.change_ring), `032.pulled-back` (own algorithm), `032.quotient-descent` (own algorithm), `032.connected-limits` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U13: T40013
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40013 id = "T40013"
    order = 16
    prerequisites = ["T40011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to descend a pulled-back form to a quotient and compute its isotropic reduction (`032.filtered-colimit`). Role: leaf. Items: `032.filtered-colimit` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/oscar_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.402: Compute isometries and adjoints using the dual and hyperbolic forms
Deliverable: A caller can run `032.isometry-group` (O(⟨1,1⟩ over ℤ) is dihedral of order 8) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute isometries and adjoints using the dual and hyperbolic forms”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/032.isometry-group`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `032.adjoint-endomorphism` (For the dot form φ* is the transpose), `032.dual-form` (The dual of [[2,1],[1,2]] over ℚ has matrix ⅓[[2,−1],[−1,2]]). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U136: T49012
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49012 id = "T49012"
    order = 17
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49003", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40010", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.402. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.402. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49003 uses T49002; T40014 uses T40016; T40015 uses T40016."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49012 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U127: T49003
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T49003 id = "T49003"
    order = 18
    prerequisites = ["T49012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute isometries and adjoints using the dual and hyperbolic forms (`032.isometry-group`). Role: leaf. Items: `032.isometric` (Hecke: is_isometric_with_isometry), `032.isometry-group` (Hecke: automorphism_group_generators), `032.similitude` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/oscar_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U14: T40014
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40014 id = "T40014"
    order = 19
    prerequisites = ["T49012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute isometries and adjoints using the dual and hyperbolic forms (`032.adjoint-endomorphism`). Role: leaf. Items: `032.adjoint-endomorphism` (own algorithm), `032.riesz-element` (own algorithm), `032.dual-form` (own algorithm), `032.hyperbolic` (Hecke: hyperbolic_plane_lattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/oscar_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U15: T40015
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40015 id = "T40015"
    order = 20
    prerequisites = ["T49012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute isometries and adjoints using the dual and hyperbolic forms (`032.metabolic`). Role: leaf. Items: `032.metabolic` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/sage_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.403: Recover the determinant line of a form from an orthogonal family and its Gram data
Deliverable: A caller can run `032.exterior-power-form` (Λ²⟨a,b⟩ = ⟨ab⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the determinant line of a form from an orthogonal family and its Gram data”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/032.exterior-power-form`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `032.gram-point` (For (1,0),(1,1) in ℤ² with dot, G = [[1,1],[1,2]]). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U137: T49013
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49013 id = "T49013"
    order = 21
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49004", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.403. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.403. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49004 uses T40017."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49013 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U128: T49004
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T49004 id = "T49004"
    order = 22
    prerequisites = ["T49013"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the determinant line of a form from an orthogonal family and its Gram data. Role: leaf. Items: `032.exterior-power-form` (own algorithm), `032.gram-point` (Sage: FreeQuadraticModule_generic.gram_matrix), `032.orthogonal-family` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/sage_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.5: Lift a commuting square of bilinear maps and transport the lift under change of values
Deliverable: A caller can run `033.lift-mono` (For 2ℤ ≤ ℤ with form xy the lift is ⟨4⟩ on the generator 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Lift a commuting square of bilinear maps and transport the lift under change of values”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/033.lift-mono`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `033.lift-transport` (For ℤ → ℚ and 2ℤ ≤ ⟨1⟩ the lift becomes ⟨4⟩ ≅ ⟨1⟩ over ℚ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U16: T40016
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40016 id = "T40016"
    order = 23
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40012", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.5. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.5. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40017 uses T40020, T40021, T40022."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40016 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U17: T40017
Paths: backends/*_arrows_bilin_module.py, leaves.json, audits/033-arrows-bilin-module.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40017 id = "T40017"
    order = 24
    prerequisites = ["T40016"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to lift a commuting square of bilinear maps and transport the lift under change of values. Role: leaf. Items: `033.arrow` (own algorithm), `033.lift-mono` (own algorithm), `033.image-factorization` (own algorithm), `033.lift-transport` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_arrows_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/033-arrows-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/033-arrows-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.200: Recover the unitary group of a Hermitian form from its adjoint involution
Deliverable: A caller can run `sesquilinear-forms.hermitian` ([[1,i],[−i,2]] is hermitian over ℤ[i]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the unitary group of a Hermitian form from its adjoint involution”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/sesquilinear-forms.hermitian`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `sesquilinear-forms.unitary-group` (U(ℤ[i],xȳ) = {±1,±i}), `sesquilinear-forms.adjoint-involution` (For the standard form on ℂ^n φ* = conjugate transpose). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U119: T48001
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T48001 id = "T48001"
    order = 25
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40013", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.200. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.200. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40018 uses T40023; T40019 uses T40024."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T48001 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U18: T40018
Paths: backends/*_sesquilinear_forms.py, leaves.json, audits/sesquilinear-forms.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40018 id = "T40018"
    order = 26
    prerequisites = ["T48001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the unitary group of a Hermitian form from its adjoint involution (`sesquilinear-forms.hermitian`). Role: leaf. Items: `sesquilinear-forms.form` (Hecke: hermitian_space), `sesquilinear-forms.hermitian` (Hecke: hermitian_lattice), `sesquilinear-forms.trace-form` (Hecke: trace_lattice_with_isometry, restrict_scalars), `sesquilinear-forms.unitary-group` (Hecke: automorphism_group_generators). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md) names the domain and the method. Answer the requests of each item in `backends/oscar_sesquilinear_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sesquilinear_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sesquilinear-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sesquilinear-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U19: T40019
Paths: backends/*_sesquilinear_forms.py, leaves.json, audits/sesquilinear-forms.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40019 id = "T40019"
    order = 27
    prerequisites = ["T48001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the unitary group of a Hermitian form from its adjoint involution (`sesquilinear-forms.adjoint-involution`). Role: leaf. Items: `sesquilinear-forms.adjoint-involution` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md) names the domain and the method. Answer the requests of each item in `backends/python_sesquilinear_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sesquilinear_forms.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sesquilinear-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sesquilinear-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.6: Construct a symplectic basis and recover the Pfaffian of an alternating form
Deliverable: A caller can run `symplectic-modules.symplectic-basis` ([[0,2],[−2,0]]⊥[[0,3],[−3,0]] has type (1,6)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct a symplectic basis and recover the Pfaffian of an alternating form”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/symplectic-modules.symplectic-basis`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `symplectic-modules.pfaffian` (pf[[0,a],[−a,0]] = a). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U20: T40020
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40020 id = "T40020"
    order = 28
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40015", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.6. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.6. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40021 uses T40027."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40020 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U21: T40021
Paths: backends/*_symplectic_modules.py, leaves.json, audits/symplectic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40021 id = "T40021"
    order = 29
    prerequisites = ["T40020"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a symplectic basis and recover the Pfaffian of an alternating form. Role: leaf. Items: `symplectic-modules.form` (own algorithm), `symplectic-modules.symplectic-basis` (Sage: Matrix.symplectic_form), `symplectic-modules.sp-group` (Sage: Sp), `symplectic-modules.pfaffian` (Sage: Matrix.pfaffian). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_symplectic_modules.py` and `backends/sage_symplectic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_symplectic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/symplectic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/symplectic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.7: Polarize a quadratic map and determine when its refinement is unique
Deliverable: A caller can run `quadratic-modules.polar` (P(x²) = 2xy) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Polarize a quadratic map and determine when its refinement is unique”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/quadratic-modules.polar`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `quadratic-modules.quadratic-refinement` (The hyperbolic plane over 𝔽_2 has 4 refinements: 3 of Arf invariant 0 and 1 of Arf invariant 1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U22: T40022
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40022 id = "T40022"
    order = 30
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40017", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40018", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.7. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.7. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40023 uses T40030; T40024 uses T40030, T40031; T40025 uses T40031."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40022 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U23: T40023
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40023 id = "T40023"
    order = 31
    prerequisites = ["T40022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to polarize a quadratic map and determine when its refinement is unique (`quadratic-modules.polar`). Role: leaf. Items: `quadratic-modules.quadratic-map` (Sage: QuadraticForm), `quadratic-modules.forget` (own algorithm), `quadratic-modules.representing-module` (own algorithm), `quadratic-modules.polar` (Sage: QuadraticForm.bilinear_map). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py` and `backends/python_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U24: T40024
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40024 id = "T40024"
    order = 32
    prerequisites = ["T40022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to polarize a quadratic map and determine when its refinement is unique (`quadratic-modules.quadratic-refinement`). Role: leaf. Items: `quadratic-modules.diagonal` (own algorithm), `quadratic-modules.polar-image` (Sage: QuadraticForm.matrix), `quadratic-modules.quadratic-refinement` (own algorithm), `quadratic-modules.orthogonal-sum` (Sage: GenusSymbol_global_ring.direct_sum). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_quadratic_modules.py` and `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U25: T40025
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40025 id = "T40025"
    order = 33
    prerequisites = ["T40022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to polarize a quadratic map and determine when its refinement is unique (`quadratic-modules.base-change`). Role: leaf. Items: `quadratic-modules.base-change` (Sage: QuadraticForm.change_ring), `quadratic-modules.change-value` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py` and `backends/python_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.404: Recover the radical, hyperbolic planes and Clifford algebra of a quadratic module
Deliverable: A caller can run `quadratic-modules.regular` (xy is regular over ℤ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the radical, hyperbolic planes and Clifford algebra of a quadratic module”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/quadratic-modules.regular`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `quadratic-modules.hyperbolic` (H(R) = xy), `quadratic-modules.clifford-algebra` (Cl(0) = Λ(M); Cl(−x² over ℝ) = ℂ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U138: T49014
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49014 id = "T49014"
    order = 34
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49005", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40019", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.404. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.404. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49005 uses T40032; T40026 uses T40032; T40027 uses T40033."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49014 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U129: T49005
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T49005 id = "T49005"
    order = 35
    prerequisites = ["T49014"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the radical, hyperbolic planes and Clifford algebra of a quadratic module (`quadratic-modules.tensor`). Role: leaf. Items: `quadratic-modules.tensor` (own algorithm), `quadratic-modules.radical` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py` and `backends/python_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U26: T40026
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40026 id = "T40026"
    order = 36
    prerequisites = ["T49014"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the radical, hyperbolic planes and Clifford algebra of a quadratic module (`quadratic-modules.regular`). Role: leaf. Items: `quadratic-modules.regular` (own algorithm), `quadratic-modules.isotropic` (own algorithm), `quadratic-modules.hyperbolic` (Sage: HyperbolicPlane_quadratic_form), `quadratic-modules.isometry-group` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_quadratic_modules.py` and `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U27: T40027
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40027 id = "T40027"
    order = 37
    prerequisites = ["T49014"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the radical, hyperbolic planes and Clifford algebra of a quadratic module (`quadratic-modules.clifford-algebra`). Role: leaf. Items: `quadratic-modules.clifford-algebra` (Sage: CliffordAlgebra). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.8: Compare quadratic spaces by diagonalization, local invariants and the Arf invariant
Deliverable: A caller can run `quadratic-spaces.diagonalize` ([[0,1],[1,0]] over ℚ ≅ ⟨2,−½⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare quadratic spaces by diagonalization, local invariants and the Arf invariant”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/quadratic-spaces.diagonalize`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `quadratic-spaces.hasse-invariant` (s_2(⟨−1,−1⟩) = −1), `quadratic-spaces.arf-invariant` (Arf(xy) = 0, Arf(x²+xy+y²) = 1 over 𝔽_2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U28: T40028
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40028 id = "T40028"
    order = 38
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40021", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40022", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40023", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.8. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.8. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40029 uses T40036; T40030 uses T40037; T40031 uses T40037, T40038; T40032 uses T40039."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40028 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U29: T40029
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40029 id = "T40029"
    order = 39
    prerequisites = ["T40028"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-spaces.diagonalize`). Role: leaf. Items: `quadratic-spaces.space` (Sage: QuadraticSpace), `quadratic-spaces.to-quadratic` (own algorithm), `quadratic-spaces.diagonalize` (Sage: QuadraticForm.rational_diagonal_form), `quadratic-spaces.squareclass` (Hecke: is_local_square, quadratic_defect). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py`, `backends/python_quadratic_spaces.py` and `backends/oscar_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U30: T40030
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40030 id = "T40030"
    order = 40
    prerequisites = ["T40028"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-spaces.hasse-invariant`). Role: leaf. Items: `quadratic-spaces.hilbert-symbol` (Sage: hilbert_symbol), `quadratic-spaces.hilbert-realization` (Sage: hilbert_conductor_inverse), `quadratic-spaces.hasse-invariant` (Sage: QuadraticForm.hasse_invariant, QuadraticForm.hasse_invariant__OMeara …), `quadratic-spaces.clifford-invariant` (Sage: QuadraticForm.clifford_invariant, QuadraticForm.clifford_conductor). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U31: T40031
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40031 id = "T40031"
    order = 41
    prerequisites = ["T40028"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-spaces.arf-invariant`). Role: leaf. Items: `quadratic-spaces.signature` (Sage: QuadraticForm.signature_vector, QuadraticForm.compute_definiteness …), `quadratic-spaces.arf-invariant` (Hecke: arf_normal_form). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py` and `backends/oscar_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U32: T40032
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40032 id = "T40032"
    order = 42
    prerequisites = ["T40028"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-modules.pfister`). Role: leaf. Items: `quadratic-modules.pfister` (Sage: DiagonalQuadraticForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.9: Recover quadratic coefficients, the Hessian and discriminants after substitution
Deliverable: A caller can run `based-quadratic-modules.discriminants` (disc(x²+xy+y²) = −3; disc(x²) = 1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover quadratic coefficients, the Hessian and discriminants after substitution”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-quadratic-modules.discriminants`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U33: T40033
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40033 id = "T40033"
    order = 43
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40025", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.9. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.9. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40034 uses T40042, T40043; T40035 uses T40043."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40033 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U34: T40034
Paths: backends/*_based_quadratic_modules.py, leaves.json, audits/based-quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40034 id = "T40034"
    order = 44
    prerequisites = ["T40033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover quadratic coefficients, the Hessian and discriminants after substitution (`based-quadratic-modules.coefficients`). Role: leaf. Items: `based-quadratic-modules.coefficients` (Sage: QuadraticForm.coefficients, DiagonalQuadraticForm), `based-quadratic-modules.to-polynomials` (Sage: QuadraticForm.polynomial, BinaryQF.from_polynomial), `based-quadratic-modules.evaluate` (Sage: QFEvaluateVector, QFEvaluateMatrix), `based-quadratic-modules.content` (Sage: BinaryQF.content, gcd, TernaryQF.primitive, BinaryQF.is_primitive). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U35: T40035
Paths: backends/*_based_quadratic_modules.py, leaves.json, audits/based-quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40035 id = "T40035"
    order = 45
    prerequisites = ["T40033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover quadratic coefficients, the Hessian and discriminants after substitution (`based-quadratic-modules.discriminants`). Role: leaf. Items: `based-quadratic-modules.discriminants` (Sage: QuadraticForm.det, QuadraticForm.disc, QuadraticForm.Gram_det), `based-quadratic-modules.adjoint` (Sage: TernaryQF.adjoint, QuadraticForm.adjoint_primitive, QuadraticForm.antiadjoint …), `based-quadratic-modules.represent-coprime` (Sage: QuadraticForm.basiclemma, QuadraticForm.basiclemmavec …), `based-quadratic-modules.ternary-xi` (Sage: TernaryQF.xi, TernaryQF.xi_rec). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.405: Transform symmetric and alternating Gram matrices by congruence and recover their invariants
Deliverable: A caller can run `matrices-r.pfaffian` (Pf [[0,3],[−3,0]] = 3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Transform symmetric and alternating Gram matrices by congruence and recover their invariants”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/matrices-r.pfaffian`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U139: T49015
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49015 id = "T49015"
    order = 46
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40026", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.405. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.405. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40036 uses T40044, T40045."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49015 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U36: T40036
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40036 id = "T40036"
    order = 47
    prerequisites = ["T49015"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transform symmetric and alternating Gram matrices by congruence and recover their invariants. Role: leaf. Items: `matrices-r.symmetric-diagonalization` (Sage: indefinite_factorization), `matrices-r.alternating-normal-form` (Sage: symplectic_form), `matrices-r.pfaffian` (Sage: pfaffian), `matrices-r.lll` (Sage: LLL). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.10: Determine whether a sum of squares exists and exhibit a representation
Deliverable: A caller can run `sums-of-squares.decision` (7 is not a sum of three squares) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine whether a sum of squares exists and exhibit a representation”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/sums-of-squares.decision`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `sums-of-squares.solution` (106 = 5² + 9²). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U37: T40037
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40037 id = "T40037"
    order = 48
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40028", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.10. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.10. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40038 uses T40049."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40037 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U38: T40038
Paths: backends/*_sums_of_squares.py, leaves.json, audits/sums-of-squares.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40038 id = "T40038"
    order = 49
    prerequisites = ["T40037"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine whether a sum of squares exists and exhibit a representation. Role: leaf. Items: `sums-of-squares.decision` (Sage: sage.rings.sum_of_squares is_sum_of_two_squares_pyx, sage.arith.misc …), `sums-of-squares.solution` (Sage: sage.rings.sum_of_squares two_squares_pyx, three_squares_pyx, four_squares_pyx …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sums-of-squares](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sums-of-squares.md) names the domain and the method. Answer the requests of each item in `backends/sage_sums_of_squares.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sums_of_squares.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sums-of-squares.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sums-of-squares.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.30: Find the saturation of a subobject with a form and test isotropy
Deliverable: A caller can run `050.saturation` (sat(ℤ(2,4)) = ℤ(1,2)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find the saturation of a subobject with a form and test isotropy”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/050.saturation`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `050.isotropic` (ℤe in U is totally isotropic). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U39: T40039
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40039 id = "T40039"
    order = 50
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40030", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.30. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.30. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40040 uses T40052, T40053; T40041 uses T40053."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40039 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U40: T40040
Paths: backends/*_subobjects_bilin_module.py, leaves.json, audits/050-subobjects-bilin-module.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40040 id = "T40040"
    order = 51
    prerequisites = ["T40039"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find the saturation of a subobject with a form and test isotropy (`050.subobject`). Role: leaf. Items: `050.subobject` (own algorithm), `050.to-module-subobjects` (Sage: FreeQuadraticModule_generic_pid.span), `050.inverse-image` (own algorithm), `050.change-lifts` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_subobjects_bilin_module.py` and `backends/sage_subobjects_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/050-subobjects-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/050-subobjects-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U41: T40041
Paths: backends/*_subobjects_bilin_module.py, leaves.json, audits/050-subobjects-bilin-module.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40041 id = "T40041"
    order = 52
    prerequisites = ["T40039"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find the saturation of a subobject with a form and test isotropy (`050.saturation`). Role: leaf. Items: `050.saturation` (Hecke: primitive_closure), `050.isotropic` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/oscar_subobjects_bilin_module.py` and `backends/python_subobjects_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/050-subobjects-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/050-subobjects-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.31: Compare the index and relative discriminant of two lattices in a rational space
Deliverable: A caller can run `rational-lattices.dual` ((2ℤ)^# = ½ℤ in ⟨1⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare the index and relative discriminant of two lattices in a rational space”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/rational-lattices.dual`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `rational-lattices.relative-discriminant` (A1 with I = 2ℤ has A^I = 0), `rational-lattices.index` ([ℤ²:D2] = 2ℤ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U43: T40043
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40043 id = "T40043"
    order = 53
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40033", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40034", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.31. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.31. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40044 uses T40057; T40045 uses T40057, T40058; T40046 uses T40058, T40059."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40043 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U44: T40044
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40044 id = "T40044"
    order = 54
    prerequisites = ["T40043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare the index and relative discriminant of two lattices in a rational space (`rational-lattices.dual`). Role: leaf. Items: `rational-lattices.lattice` (Sage: FreeQuadraticModule_generic_pid.span), `rational-lattices.ambient` (Hecke: ambient_space), `rational-lattices.equal` (Hecke: is_sublattice), `rational-lattices.dual` (Hecke: dual). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_rational_lattices.py` and `backends/oscar_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U45: T40045
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40045 id = "T40045"
    order = 55
    prerequisites = ["T40043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare the index and relative discriminant of two lattices in a rational space (`rational-lattices.relative-discriminant`). Role: leaf. Items: `rational-lattices.sum` (Hecke: intersect), `rational-lattices.relative-discriminant` (Hecke: discriminant_group), `rational-lattices.scale` (Hecke: scale, norm, volume), `rational-lattices.i-modular` (Hecke: is_modular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U46: T40046
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40046 id = "T40046"
    order = 56
    prerequisites = ["T40043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare the index and relative discriminant of two lattices in a rational space (`rational-lattices.index`). Role: leaf. Items: `rational-lattices.integral` (Hecke: is_integral), `rational-lattices.scale-space` (Hecke: rescale), `rational-lattices.index` (own algorithm), `rational-lattices.determinant-class` (Hecke: pseudo_basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rational_lattices.py` and `backends/python_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.407: Recover a maximal lattice from local modifications and neighbours
Deliverable: A caller can run `rational-lattices.neighbours` (The 2-neighbours of ℤ^8 with respect to (1^8) include E8) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover a maximal lattice from local modifications and neighbours”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/rational-lattices.neighbours`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `rational-lattices.maximal` (E8 is maximal for 𝔞 = ℤ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U140: T49016
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49016 id = "T49016"
    order = 57
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49006", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.407. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.407. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40047 uses T49006."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49016 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U47: T40047
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40047 id = "T40047"
    order = 58
    prerequisites = ["T49016"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a maximal lattice from local modifications and neighbours. Role: leaf. Items: `rational-lattices.localize` (Hecke: local_basis_matrix), `rational-lattices.local-modification` (Sage: local_modification), `rational-lattices.neighbours` (Sage: TernaryQF.find_p_neighbor_from_vec, QuadraticForm.neighbor_iteration …), `rational-lattices.maximal` (Hecke: maximal_integral_lattice, is_maximal_integral). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rational_lattices.py` and `backends/sage_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.32: Recover the pairing of a finite quadratic module and its action in the Weil representation
Deliverable: A caller can run `finite-quadratic-modules.bilinear-of-quadratic` (q(1) = 2/3 on ℤ/3 ↦ b(1,1) = 2/3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the pairing of a finite quadratic module and its action in the Weil representation”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/finite-quadratic-modules.bilinear-of-quadratic`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `finite-quadratic-modules.isotropic-submodules` (u(2) has isotropic H = 0, ⟨e⟩, ⟨f⟩), `finite-quadratic-modules.weil-representation` (For A = 0 it is trivial). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U48: T40048
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40048 id = "T40048"
    order = 59
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40036", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40037", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.32. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.32. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40049 uses T40062; T40050 uses T40062, T40063; T40051 uses T40063."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40048 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U49: T40049
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40049 id = "T40049"
    order = 60
    prerequisites = ["T40048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the pairing of a finite quadratic module and its action in the Weil representation (`finite-quadratic-modules.bilinear-of-quadratic`). Role: leaf. Items: `finite-quadratic-modules.bilinear` (Sage: TorsionQuadraticModule), `finite-quadratic-modules.quadratic` (Sage: TorsionQuadraticForm, TorsionQuadraticModule.gram_matrix_quadratic), `finite-quadratic-modules.bilinear-of-quadratic` (own algorithm), `finite-quadratic-modules.primary` (Sage: TorsionQuadraticModule.primary_part). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py` and `backends/python_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U50: T40050
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40050 id = "T40050"
    order = 61
    prerequisites = ["T40048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the pairing of a finite quadratic module and its action in the Weil representation (`finite-quadratic-modules.isotropic-submodules`). Role: leaf. Items: `finite-quadratic-modules.length` (Hecke: elementary_divisors), `finite-quadratic-modules.orthogonal-submodule` (Sage: TorsionQuadraticModule.orthogonal_submodule_to), `finite-quadratic-modules.isotropic-submodules` (Sage: TorsionQuadraticModule.all_submodules), `finite-quadratic-modules.orthogonal-group` (Sage: TorsionQuadraticModule.orthogonal_group). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_finite_quadratic_modules.py` and `backends/sage_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U51: T40051
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T40051 id = "T40051"
    order = 62
    prerequisites = ["T40048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the pairing of a finite quadratic module and its action in the Weil representation (`finite-quadratic-modules.weil-representation`). Role: leaf. Items: `finite-quadratic-modules.sum-and-twist` (Sage: TorsionQuadraticModule.twist), `finite-quadratic-modules.gauss-sum` (Sage: TorsionQuadraticModule.brown_invariant), `finite-quadratic-modules.weil-representation` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py` and `backends/python_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.33: Recover a lattice’s rational form and its even sublattice
Deliverable: A caller can run `034.norm` (In A2 the norm of e_1+e_2 is 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover a lattice’s rational form and its even sublattice”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.norm`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `034.even-sublattice` (The even sublattice of ⟨1⟩^{⊥n} is D_n). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U52: T40052
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40052 id = "T40052"
    order = 63
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40039", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.33. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.33. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40053 uses T40066, T40067; T40054 uses T40067."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40052 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U53: T40053
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40053 id = "T40053"
    order = 64
    prerequisites = ["T40052"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a lattice’s rational form and its even sublattice (`034.norm`). Role: leaf. Items: `034.lattice` (Sage: IntegralLattice), `034.to-rational-lattices` (own algorithm), `034.norm` (own algorithm), `034.even` (Sage: GenusSymbol_global_ring.is_even, QuadraticForm.is_odd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U54: T40054
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40054 id = "T40054"
    order = 65
    prerequisites = ["T40052"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a lattice’s rational form and its even sublattice (`034.even-sublattice`). Role: leaf. Items: `034.to-even-quadratic` (Sage: FreeQuadraticModule_integer_symmetric.quadratic_form), `034.even-sublattice` (Hecke: even_sublattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.408: Compute the discriminant form and determinant from the metric dual of an integral lattice
Deliverable: A caller can run `034.metric-dual` (A1^# = ½A1 and N = ½ at the generator) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the discriminant form and determinant from the metric dual of an integral lattice”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.metric-dual`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `034.discriminant-quadratic-form` (A1: q_A(generator) = ½ mod 2; E7: 3/2 mod 2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U141: T49017
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49017 id = "T49017"
    order = 66
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49007", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40040", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.408. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.408. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49006 uses T40068; T40055 uses T40068; T40056 uses T40069."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49017 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U130: T49006
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T49006 id = "T49006"
    order = 67
    prerequisites = ["T49017"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the discriminant form and determinant from the metric dual of an integral lattice (`034.metric-dual`). Role: leaf. Items: `034.metric-dual` (Sage: FreeQuadraticModule_integer_symmetric.dual_lattice), `034.dual-comparison` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U55: T40055
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40055 id = "T40055"
    order = 68
    prerequisites = ["T49017"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the discriminant form and determinant from the metric dual of an integral lattice (`034.discriminant-quadratic-form`). Role: leaf. Items: `034.discriminant-group` (Sage: FreeQuadraticModule_integer_symmetric.discriminant_group), `034.discriminant-bilinear-form` (Hecke: discriminant_group), `034.discriminant-quadratic-form` (Sage: FreeQuadraticModule_integer_symmetric.discriminant_group), `034.discriminant-form-arrows` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U56: T40056
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40056 id = "T40056"
    order = 69
    prerequisites = ["T49017"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the discriminant form and determinant from the metric dual of an integral lattice (`034.unimodular`). Role: leaf. Items: `034.unimodular` (Hecke: is_unimodular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.34: Check characteristic-vector congruences and level in an orthogonal sum
Deliverable: A caller can run `034.characteristic-vector` (For ⟨1⟩^{⊥8}, w = (1,…,1), N(w) = 8 ≡ 8) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Check characteristic-vector congruences and level in an orthogonal sum”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.characteristic-vector`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `034.level` (level A1 = 4, level A2 = 3, level E8 = 1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U57: T40057
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40057 id = "T40057"
    order = 70
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40042", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.34. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.34. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40058 uses T40072."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40057 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U58: T40058
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40058 id = "T40058"
    order = 71
    prerequisites = ["T40057"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to check characteristic-vector congruences and level in an orthogonal sum. Role: leaf. Items: `034.characteristic-vector` (own algorithm), `034.elementary` (Hecke: is_elementary, is_primary), `034.level` (Sage: TernaryQF.level), `034.rank-one` (Sage: DiagonalQuadraticForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/python_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/sage_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.409: Recover primitive glue and construct an even overlattice from isotropic data
Deliverable: A caller can run `034.primitive-glue` (E7 and A1 in E8: q_{E7} = 3/2 = −½ mod 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover primitive glue and construct an even overlattice from isotropic data”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.primitive-glue`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `034.maximal-overlattice` (A maximal even overlattice of A1^{⊥8} is E8). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U142: T49018
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49018 id = "T49018"
    order = 72
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49008", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40043", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.409. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.409. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40059 uses T49007; T40060 uses T40074."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49018 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U59: T40059
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40059 id = "T40059"
    order = 73
    prerequisites = ["T49018"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover primitive glue and construct an even overlattice from isotropic data (`034.primitive-glue`). Role: leaf. Items: `034.primitive` (Hecke: is_primitive), `034.overlattice` (Sage: FreeQuadraticModule_integer_symmetric.overlattice), `034.primitive-glue` (Hecke: primitive_extension), `034.even-overlattice` (Sage: IntegralLatticeGluing). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py` and `backends/sage_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U60: T40060
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40060 id = "T40060"
    order = 74
    prerequisites = ["T49018"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover primitive glue and construct an even overlattice from isotropic data (`034.maximal-overlattice`). Role: leaf. Items: `034.maximal-overlattice` (Sage: FreeQuadraticModule_integer_symmetric.maximal_overlattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.410: Construct the root lattice, its dual and the reflection subgroup of its orthogonal group
Deliverable: A caller can run `034.reflection` (In A2, s_{e_1}(e_2) = e_1+e_2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct the root lattice, its dual and the reflection subgroup of its orthogonal group”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.reflection`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `034.orthogonal-group` (|O(E8)| = 696729600, O(U) ≅ (ℤ/2)²). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U143: T49019
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49019 id = "T49019"
    order = 75
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49009", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.410. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.410. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49007 uses T49008; T40061 uses T49008, T40075."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49019 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U131: T49007
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T49007 id = "T49007"
    order = 76
    prerequisites = ["T49019"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct the root lattice, its dual and the reflection subgroup of its orthogonal group (`034.reflection`). Role: leaf. Items: `034.divisibility` (Hecke: divisibility), `034.reflection` (Hecke: reflection), `034.roots` (Hecke: root_sublattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U61: T40061
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T40061 id = "T40061"
    order = 77
    prerequisites = ["T49019"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct the root lattice, its dual and the reflection subgroup of its orthogonal group (`034.orthogonal-group`). Role: leaf. Items: `034.orthogonal-group` (Sage: FreeQuadraticModule_integer_symmetric.orthogonal_group), `034.root-lattice` (Sage: IntegralLattice), `034.even-unimodular` (Hecke: k3_lattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.35: Compare a lattice isometry with its action on the discriminant and test extension
Deliverable: A caller can run `034.extend-isometry` ((−1 on A1, 1 on E7) extends to E8) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare a lattice isometry with its action on the discriminant and test extension”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.extend-isometry`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `rational-lattices.real-space-lattice` (covol(A2) = √3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U62: T40062
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40062 id = "T40062"
    order = 78
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40045", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40046", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.35. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.35. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40063 uses T40078; T40064 uses T40080."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40062 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U63: T40063
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40063 id = "T40063"
    order = 79
    prerequisites = ["T40062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare a lattice isometry with its action on the discriminant and test extension (`034.extend-isometry`). Role: leaf. Items: `034.extend-isometry` (Hecke: primitive_extension), `034.eichler-transvection` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U64: T40064
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40064 id = "T40064"
    order = 80
    prerequisites = ["T40062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare a lattice isometry with its action on the discriminant and test extension (`rational-lattices.real-space-lattice`). Role: leaf. Items: `rational-lattices.real-space-lattice` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.202: Test representation of a value and construct a Witt decomposition using local invariants
Deliverable: A caller can run `quadratic-spaces.hasse-minkowski` (⟨1,1⟩ ≅ ⟨5,5⟩ over ℚ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Test representation of a value and construct a Witt decomposition using local invariants”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/quadratic-spaces.hasse-minkowski`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `quadratic-spaces.witt-decomposition` (⟨1,−1,2⟩ ≅ H ⊥ ⟨2⟩). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U121: T48003
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T48003 id = "T48003"
    order = 81
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40047", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40048", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.202. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.202. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40065 uses T40081; T40066 uses T40081, T40082; T40067 uses T40082, T40083."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T48003 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U65: T40065
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40065 id = "T40065"
    order = 82
    prerequisites = ["T48003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to test representation of a value and construct a Witt decomposition using local invariants (`quadratic-spaces.hasse-minkowski`). Role: leaf. Items: `quadratic-spaces.reflections` (Hecke: _witts_theorem), `quadratic-spaces.witt-cancellation` (Hecke: _witts_theorem), `quadratic-spaces.local-classification` (Hecke: is_isometric), `quadratic-spaces.hasse-minkowski` (Sage: QuadraticForm.is_rationally_isometric). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/oscar_quadratic_spaces.py` and `backends/sage_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U66: T40066
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40066 id = "T40066"
    order = 83
    prerequisites = ["T48003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to test representation of a value and construct a Witt decomposition using local invariants (`quadratic-spaces.witt-decomposition`). Role: leaf. Items: `quadratic-spaces.isotropic` (Sage: QuadraticForm.is_isotropic, QuadraticForm.is_anisotropic …), `quadratic-spaces.witt-decomposition` (Hecke: _maximal_isotropic_subspace), `quadratic-spaces.witt-ring` (Macaulay2: makeGWClass, getAnisotropicPart), `quadratic-spaces.parametrize-quadric` (PARI: qfparam). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py`, `backends/oscar_quadratic_spaces.py`, `backends/macaulay2_quadratic_spaces.py` and `backends/pari_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U67: T40067
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40067 id = "T40067"
    order = 84
    prerequisites = ["T48003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to test representation of a value and construct a Witt decomposition using local invariants (`quadratic-spaces.from-invariants`). Role: leaf. Items: `quadratic-spaces.from-invariants` (Sage: quadratic_form_from_invariants), `quadratic-spaces.spinor-norm` (Hecke: spinor_norm), `quadratic-spaces.finite-field-count` (Sage: QuadraticForm.count_modp_solutions__by_Gauss_sum), `quadratic-spaces.quaternion` (Sage: QuaternionAlgebra). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py` and `backends/oscar_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.36: Recover local Jordan components and compare representation densities of lattices
Deliverable: A caller can run `local-lattices.jordan` (A2 over ℤ_3 ≅ ⟨2⟩⊥⟨6⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover local Jordan components and compare representation densities of lattices”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/local-lattices.jordan`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `local-lattices.isometric` (A2 ≅ ⟨2,6⟩ over ℤ_3), `local-lattices.density` (For x²+y², m = 1, p = 3: α_3 = 4/3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U68: T40068
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40068 id = "T40068"
    order = 85
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40050", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40051", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.36. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.36. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40069 uses T40086; T40070 uses T40087; T40071 uses T40087, T40088."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40068 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U69: T40069
Paths: backends/*_local_lattices.py, leaves.json, audits/local-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40069 id = "T40069"
    order = 86
    prerequisites = ["T40068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover local Jordan components and compare representation densities of lattices (`local-lattices.places`). Role: leaf. Items: `local-lattices.places` (Hecke: bad_primes), `local-lattices.finite-adeles` (own algorithm), `local-lattices.ring-adeles` (own algorithm), `local-lattices.unimodular-odd` (Hecke: jordan_decomposition). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_local_lattices.py` and `backends/python_local_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_local_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/local-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/local-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U70: T40070
Paths: backends/*_local_lattices.py, leaves.json, audits/local-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40070 id = "T40070"
    order = 87
    prerequisites = ["T40068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover local Jordan components and compare representation densities of lattices (`local-lattices.jordan`). Role: leaf. Items: `local-lattices.jordan` (Sage: QuadraticForm.jordan_blocks_by_scale_and_unimodular …), `local-lattices.dyadic-normal-form` (Sage: QuadraticForm.local_normal_form, QuadraticForm.local_genus_symbol), `local-lattices.isometric` (Sage: QuadraticForm.is_locally_equivalent_to), `local-lattices.represents` (Sage: QuadraticForm.is_locally_represented_number_at_place …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_local_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_local_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/local-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/local-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U71: T40071
Paths: backends/*_local_lattices.py, leaves.json, audits/local-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40071 id = "T40071"
    order = 88
    prerequisites = ["T40068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover local Jordan components and compare representation densities of lattices (`local-lattices.density`). Role: leaf. Items: `local-lattices.congruence-count` (Sage: QuadraticForm.count_congruence_solutions …), `local-lattices.density` (Sage: QuadraticForm.local_density, QuadraticForm.local_primitive_density …), `local-lattices.mass-factor` (Sage: QuadraticForm.conway_p_mass, QuadraticForm.conway_diagonal_factor …), `local-lattices.spinor-norm-group` (Hecke: _spinor_generators). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_local_lattices.py` and `backends/oscar_local_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_local_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/local-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/local-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.411: Compare discriminant forms with local normal forms and recover their Witt classes
Deliverable: A caller can run `finite-quadratic-modules.milgram` (E8: 1 = e^{2πi}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare discriminant forms with local normal forms and recover their Witt classes”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/finite-quadratic-modules.milgram`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `finite-quadratic-modules.witt-class` (W(ℤ) = ℤ by the signature). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U144: T49020
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49020 id = "T49020"
    order = 89
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40052", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.411. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.411. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40072 uses T40089; T40073 uses T40089."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49020 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U72: T40072
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40072 id = "T40072"
    order = 90
    prerequisites = ["T49020"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare discriminant forms with local normal forms and recover their Witt classes (`finite-quadratic-modules.milgram`). Role: leaf. Items: `finite-quadratic-modules.normal-form` (Sage: TorsionQuadraticModule.normal_form), `finite-quadratic-modules.isometric` (Hecke: is_isometric_with_isometry, is_anti_isometric_with_anti_isometry), `finite-quadratic-modules.milgram` (Sage: TorsionQuadraticModule.brown_invariant), `finite-quadratic-modules.parity-delta` (Hecke: is_elementary). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py` and `backends/oscar_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U73: T40073
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40073 id = "T40073"
    order = 91
    prerequisites = ["T49020"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare discriminant forms with local normal forms and recover their Witt classes (`finite-quadratic-modules.witt-class`). Role: leaf. Items: `finite-quadratic-modules.witt-class` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.37: Recover genus symbols and mass from local data and the discriminant form
Deliverable: A caller can run `lattice-genera.exists` (1^{+8}_{II}, (8,0) exists) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover genus symbols and mass from local data and the discriminant form”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/lattice-genera.exists`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `lattice-genera.discriminant-form` (gen(E7) ↦ q = 3/2 on ℤ/2), `lattice-genera.mass` (mass(II_{8,0}) = 1/696729600). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U74: T40074
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40074 id = "T40074"
    order = 92
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40054", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40055", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.37. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.37. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40075 uses T40092; T40076 uses T40092, T40093; T40077 uses T40093."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40074 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U75: T40075
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40075 id = "T40075"
    order = 93
    prerequisites = ["T40074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover genus symbols and mass from local data and the discriminant form (`lattice-genera.exists`). Role: leaf. Items: `lattice-genera.same-genus` (Sage: Genus), `lattice-genera.symbols` (Sage: QuadraticForm.CS_genus_symbol_list, QuadraticForm.global_genus_symbol …), `lattice-genera.exists` (Sage: genera), `lattice-genera.nikulin-exists` (Sage: TorsionQuadraticModule.is_genus). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U76: T40076
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40076 id = "T40076"
    order = 94
    prerequisites = ["T40074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover genus symbols and mass from local data and the discriminant form (`lattice-genera.discriminant-form`). Role: leaf. Items: `lattice-genera.nikulin-genus` (Hecke: genus), `lattice-genera.discriminant-form` (Sage: GenusSymbol_global_ring.discriminant_form), `lattice-genera.adelic-description` (own algorithm), `lattice-genera.mass` (Sage: QuadraticForm.conway_mass, QuadraticForm.conway_standard_mass …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lattice_genera.py`, `backends/sage_lattice_genera.py` and `backends/python_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U77: T40077
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40077 id = "T40077"
    order = 95
    prerequisites = ["T40074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover genus symbols and mass from local data and the discriminant form (`lattice-genera.spinor-genus`). Role: leaf. Items: `lattice-genera.spinor-genus` (Sage: GenusSymbol_global_ring.spinor_generators). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py` and `backends/oscar_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.412: Construct a genus representative and test uniqueness and primitive embeddings
Deliverable: A caller can run `lattice-genera.nikulin-unique` (U⊥E8(−2) is unique in its genus) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct a genus representative and test uniqueness and primitive embeddings”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/lattice-genera.nikulin-unique`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `lattice-genera.representative` (For II_{8,0} the output is ≅ E8), `lattice-genera.embeds-in-genus` (⟨7⟩ embeds in gen(⟨1⟩^{⊥4})). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U145: T49021
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49021 id = "T49021"
    order = 96
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49010", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40056", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.412. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.412. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49008 uses T49009, T40094; T40078 uses T40094; T40079 uses T40095."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49021 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U132: T49008
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T49008 id = "T49008"
    order = 97
    prerequisites = ["T49021"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a genus representative and test uniqueness and primitive embeddings (`lattice-genera.nikulin-unique`). Role: leaf. Items: `lattice-genera.strong-approximation` (Hecke: genus_representatives), `lattice-genera.nikulin-unique` (Hecke: spinor_genera_in_genus), `lattice-genera.sum-of-genera` (Sage: GenusSymbol_global_ring.direct_sum). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py` and `backends/oscar_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U78: T40078
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40078 id = "T40078"
    order = 98
    prerequisites = ["T49021"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a genus representative and test uniqueness and primitive embeddings (`lattice-genera.representative`). Role: leaf. Items: `lattice-genera.representative` (Sage: GenusSymbol_global_ring.representative), `lattice-genera.embeds-in-genus` (Hecke: is_locally_represented_by). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py` and `backends/oscar_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U79: T40079
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40079 id = "T40079"
    order = 99
    prerequisites = ["T49021"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a genus representative and test uniqueness and primitive embeddings (`finite-quadratic-modules.realize`). Role: leaf. Items: `finite-quadratic-modules.realize` (Sage: TorsionQuadraticModule.genus). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.38: Recover a Gram matrix, dual basis and elementary divisors under change of basis
Deliverable: A caller can run `based-lattices.to-gram-matrix` (Hom([[4]],[[1]]) = {2,−2}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover a Gram matrix, dual basis and elementary divisors under change of basis”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-lattices.to-gram-matrix`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `based-lattices.change-basis` (P = [[1,1],[0,1]] sends diag(1,1) to [[1,1],[1,2]]). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U80: T40080
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40080 id = "T40080"
    order = 100
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40058", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.38. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.38. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40081 uses T40098."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40080 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U81: T40081
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40081 id = "T40081"
    order = 101
    prerequisites = ["T40080"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a Gram matrix, dual basis and elementary divisors under change of basis. Role: leaf. Items: `based-lattices.gram` (Sage: IntegralLattice), `based-lattices.forget-basis` (own algorithm), `based-lattices.to-gram-matrix` (Hecke: gram_matrix), `based-lattices.change-basis` (Sage: QFEvaluateMatrix). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_lattices.py`, `backends/python_based_lattices.py` and `backends/oscar_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.413: Reduce a lattice basis and use it to find a nearby lattice point
Deliverable: A caller can run `based-lattices.is-lll-reduced` ([[2,1],[1,2]] is ¾-reduced) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Reduce a lattice basis and use it to find a nearby lattice point”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-lattices.is-lll-reduced`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `based-lattices.lll` (Input [[1,3],[3,10]] gives diag(1,1)), `based-lattices.nearest-plane` (In ℤ², t = (0.4,0.6) ↦ (0,1)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U146: T49022
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49022 id = "T49022"
    order = 102
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49011", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40059", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.413. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.413. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40082 uses T49010, T40100; T40083 uses T40100."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49022 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U82: T40082
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40082 id = "T40082"
    order = 103
    prerequisites = ["T49022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce a lattice basis and use it to find a nearby lattice point (`based-lattices.is-lll-reduced`). Role: leaf. Items: `based-lattices.gram-schmidt` (Sage: QuadraticForm.rational_diagonal_form), `based-lattices.is-lll-reduced` (Hecke: is_lll_reduced), `based-lattices.lll` (Sage: FreeQuadraticModule_integer_symmetric.LLL …), `based-lattices.indefinite-lll` (PARI: qflllgram). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_lattices.py`, `backends/oscar_based_lattices.py` and `backends/pari_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U83: T40083
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40083 id = "T40083"
    order = 104
    prerequisites = ["T49022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce a lattice basis and use it to find a nearby lattice point (`based-lattices.nearest-plane`). Role: leaf. Items: `based-lattices.size-reduced` (own algorithm), `based-lattices.nearest-plane` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.43: Classify hyperbolic isometries and recover geodesics and translation lengths
Deliverable: A caller can run `hyperbolic-spaces.geodesic` (Through i and 1+i: circle centre ½, radius √5/2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify hyperbolic isometries and recover geodesics and translation lengths”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/hyperbolic-spaces.geodesic`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `hyperbolic-spaces.classification` (S elliptic, T parabolic, [[2,1],[1,1]] hyperbolic), `hyperbolic-spaces.translation-length` (diag(2,½): ℓ = 2 log 2, axis from 0 to ∞). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U105: T40105
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40105 id = "T40105"
    order = 105
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40077", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40078", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.43. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.43. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40106 uses T40128; T40107 uses T40128, T40129; T40108 uses T40129."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40105 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U106: T40106
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40106 id = "T40106"
    order = 106
    prerequisites = ["T40105"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify hyperbolic isometries and recover geodesics and translation lengths (`hyperbolic-spaces.hyperboloid`). Role: leaf. Items: `hyperbolic-spaces.hyperboloid` (Sage: HyperbolicModelHM), `hyperbolic-spaces.models` (Sage: HyperbolicModelUHP, HyperbolicModelPD, HyperbolicModelKM, HyperbolicModelHM), `hyperbolic-spaces.distance` (Sage: HyperbolicModel.dist), `hyperbolic-spaces.boundary` (Sage: HyperbolicPoint.is_boundary). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U107: T40107
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40107 id = "T40107"
    order = 107
    prerequisites = ["T40105"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify hyperbolic isometries and recover geodesics and translation lengths (`hyperbolic-spaces.geodesic`). Role: leaf. Items: `hyperbolic-spaces.geodesic` (Sage: HyperbolicGeodesic, HyperbolicGeodesic.ideal_endpoints …), `hyperbolic-spaces.geodesic-pairs` (Sage: HyperbolicGeodesic.intersection, HyperbolicGeodesic.is_asymptotically_parallel …), `hyperbolic-spaces.isometry-group` (Sage: HyperbolicIsometry, HyperbolicIsometry.matrix …), `hyperbolic-spaces.classification` (Sage: HyperbolicIsometry.classification). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U108: T40108
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40108 id = "T40108"
    order = 108
    prerequisites = ["T40105"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify hyperbolic isometries and recover geodesics and translation lengths (`hyperbolic-spaces.translation-length`). Role: leaf. Items: `hyperbolic-spaces.translation-length` (Sage: HyperbolicIsometry.translation_length, HyperbolicIsometry.axis …), `hyperbolic-spaces.isometry-from-data` (Sage: HyperbolicModel.isometry_from_fixed_points), `hyperbolic-spaces.reflection` (Sage: HyperbolicGeodesic.reflection_involution), `hyperbolic-spaces.horospheres` (SnapPy: cusp_neighborhood). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_hyperbolic_spaces.py` and `backends/snappy_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.201: Recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays
Deliverable: A caller can run `convex-polyhedra.from-inequalities` (x ≥ 0, y ≥ 0, x+y ≤ 1: triangle) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/convex-polyhedra.from-inequalities`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `hyperbolic-spaces.polyhedra` (Ideal triangle: area π; regular ideal tetrahedron: volume 1.0149 to four decimals), `rational-cones.face-lattice` (Quadrant: 4 faces), `rational-cones.extreme-rays` (x,y ≥ 0, x+y ≥ 0: rays e_1,e_2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U120: T48002
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T48002 id = "T48002"
    order = 109
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40031", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T49013", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40079", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.201. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.201. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40042 uses T40054; T40109 uses T40130; T40110 uses T40131."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T48002 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U42: T40042
Paths: backends/*_convex_polyhedra.py, leaves.json, audits/convex-polyhedra.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40042 id = "T40042"
    order = 110
    prerequisites = ["T48002"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays (`convex-polyhedra.from-inequalities`). Role: leaf. Items: `convex-polyhedra.from-inequalities` (Sage: Polyhedron). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [convex-polyhedra](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/convex-polyhedra.md) names the domain and the method. Answer the requests of each item in `backends/sage_convex_polyhedra.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_convex_polyhedra.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/convex-polyhedra.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/convex-polyhedra.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U109: T40109
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40109 id = "T40109"
    order = 111
    prerequisites = ["T48002"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays (`hyperbolic-spaces.polyhedra`). Role: leaf. Items: `hyperbolic-spaces.polyhedra` (Oscar: vinberg_algorithm), `hyperbolic-spaces.discrete-group` (SnapPy: dirichlet_domain, DirichletDomain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/oscar_hyperbolic_spaces.py` and `backends/snappy_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U110: T40110
Paths: backends/*_rational_cones.py, leaves.json, audits/rational-cones.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40110 id = "T40110"
    order = 112
    prerequisites = ["T48002"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays (`rational-cones.face-lattice`). Role: leaf. Items: `rational-cones.face-lattice` (Sage: ConvexRationalPolyhedralCone.face_lattice, ConvexRationalPolyhedralCone.facets …), `rational-cones.extreme-rays` (Sage: IntegralRayCollection.rays, ConvexRationalPolyhedralCone.lines). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-cones](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-cones.md) names the domain and the method. Answer the requests of each item in `backends/sage_rational_cones.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_cones.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-cones.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-cones.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.39: Recover the minimum and covering radius of a definite lattice from short vectors
Deliverable: A caller can run `definite-lattices.short-vectors` (E8: 240 vectors of norm 2, 2160 of norm 4) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the minimum and covering radius of a definite lattice from short vectors”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/definite-lattices.short-vectors`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U84: T40084
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40084 id = "T40084"
    order = 113
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40061", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.39. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.39. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40085 uses T40103, T40104; T40086 uses T40104."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40084 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U85: T40085
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40085 id = "T40085"
    order = 114
    prerequisites = ["T40084"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the minimum and covering radius of a definite lattice from short vectors (`definite-lattices.short-vectors`). Role: leaf. Items: `definite-lattices.to-rational` (Hecke: is_positive_definite), `definite-lattices.to-euclidean` (own algorithm), `definite-lattices.short-vectors` (Sage: FreeQuadraticModule_integer_symmetric.short_vectors …), `definite-lattices.close-vectors` (Sage: FreeQuadraticModule_integer_symmetric.enumerate_close_vectors). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_definite_lattices.py`, `backends/python_definite_lattices.py` and `backends/sage_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U86: T40086
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40086 id = "T40086"
    order = 115
    prerequisites = ["T40084"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the minimum and covering radius of a definite lattice from short vectors (`definite-lattices.voronoi-cell`). Role: leaf. Items: `definite-lattices.voronoi-cell` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_definite_lattices.py` and `backends/sage_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.414: Distinguish definite lattices by theta series, root systems and explicit isometries
Deliverable: A caller can run `definite-lattices.theta-series` (θ_{E8} = 1+240q+2160q²+6720q³+…) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Distinguish definite lattices by theta series, root systems and explicit isometries”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/definite-lattices.theta-series`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `definite-lattices.isometry` (A3 ≅ D3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U147: T49023
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49023 id = "T49023"
    order = 116
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T49012", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40062", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.414. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.414. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T49009 uses T49011; T40087 uses T40105; T40088 uses T40105, T40106."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49023 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U133: T49009
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T49009 id = "T49009"
    order = 117
    prerequisites = ["T49023"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to distinguish definite lattices by theta series, root systems and explicit isometries (`definite-lattices.theta-series`). Role: leaf. Items: `definite-lattices.theta-series` (Sage: QuadraticForm.theta_series, QuadraticForm.theta_by_pari …), `definite-lattices.theta-modular` (own algorithm), `definite-lattices.theta-harmonic` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_definite_lattices.py` and `backends/sage_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U87: T40087
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40087 id = "T40087"
    order = 118
    prerequisites = ["T49023"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to distinguish definite lattices by theta series, root systems and explicit isometries (`definite-lattices.isometry`). Role: leaf. Items: `definite-lattices.theta-degree-g` (Sage: QuadraticForm.theta_series_degree_2), `definite-lattices.automorphism-group` (Sage: QuadraticForm.automorphism_group, TernaryQF.automorphisms …), `definite-lattices.isometry` (Sage: QuadraticForm.is_globally_equivalent_to), `definite-lattices.perfect-form` (PARI: qfperfection). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_definite_lattices.py` and `backends/pari_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U88: T40088
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40088 id = "T40088"
    order = 119
    prerequisites = ["T49023"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to distinguish definite lattices by theta series, root systems and explicit isometries (`definite-lattices.sublattices`). Role: leaf. Items: `definite-lattices.sublattices` (own algorithm), `definite-lattices.niemeier` (Hecke: genus_representatives). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_definite_lattices.py` and `backends/oscar_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.40: Test existence of primitive embeddings and isometries of integral lattices
Deliverable: A caller can run `034.primitive-embedding-exists` (Every even lattice of signature (1,ρ−1) with ρ ≤ 10 embeds primitively in Λ_K3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Test existence of primitive embeddings and isometries of integral lattices”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.primitive-embedding-exists`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `034.isometric` (U⊥E8² ≅ U⊥D16⁺), `034.represents` (⟨1,1,1⟩ represents 3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U89: T40089
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40089 id = "T40089"
    order = 120
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40064", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.40. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.40. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40090 uses T40109; T40091 uses T40109, T40110."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40089 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U90: T40090
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40090 id = "T40090"
    order = 121
    prerequisites = ["T40089"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to test existence of primitive embeddings and isometries of integral lattices (`034.primitive-embedding-exists`). Role: leaf. Items: `034.orthogonal-decomposition` (Hecke: irreducible_components), `034.primitive-embedding-exists` (Hecke: embed_in_unimodular), `034.o-plus` (own algorithm), `034.isometric` (Sage: QuadraticForm.is_globally_equivalent_to). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py`, `backends/python_integral_lattice.py` and `backends/sage_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U91: T40091
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40091 id = "T40091"
    order = 122
    prerequisites = ["T40089"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to test existence of primitive embeddings and isometries of integral lattices (`034.represents`). Role: leaf. Items: `034.represents` (Sage: QuadraticForm.is_locally_represented_number), `034.homogeneous-space` (Hecke: vectors_of_square_and_divisibility). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.415: Find a short basis and verify congruence of the resulting Gram matrices
Deliverable: A caller can run `based-lattices.short-basis` (For E8 a basis of norm-2 vectors exists) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find a short basis and verify congruence of the resulting Gram matrices”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-lattices.short-basis`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U148: T49024
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T49024 id = "T49024"
    order = 123
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40065", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.415. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.415. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40092 uses T40111."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T49024 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U92: T40092
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T40092 id = "T40092"
    order = 124
    prerequisites = ["T49024"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find a short basis and verify congruence of the resulting Gram matrices. Role: leaf. Items: `based-lattices.hkz` (own algorithm), `based-lattices.minkowski` (Sage: QuadraticForm.minkowski_reduction …), `based-lattices.short-basis` (Sage: QuadraticForm.basis_of_short_vectors). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_based_lattices.py` and `backends/sage_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.203: Enumerate a genus by neighbours and identify its definite root lattices
Deliverable: A caller can run `lattice-genera.representatives` (The genus of ⟨1⟩^{⊥9} gives ⟨1⟩^{⊥9}, E8⊥⟨1⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Enumerate a genus by neighbours and identify its definite root lattices”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/lattice-genera.representatives`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `lattice-genera.neighbour-graph` (For E8, p = 2, the single entry is 135), `definite-lattices.ade-classification` (A3 = D3 is counted once). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U122: T48004
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T48004 id = "T48004"
    order = 125
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40066", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40067", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.203. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.203. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40093 uses T40112; T40094 uses T40113."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T48004 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U93: T40093
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40093 id = "T40093"
    order = 126
    prerequisites = ["T48004"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to enumerate a genus by neighbours and identify its definite root lattices (`lattice-genera.representatives`). Role: leaf. Items: `lattice-genera.finite-classes` (Hecke: genus_representatives), `lattice-genera.representatives` (Sage: GenusSymbol_global_ring.representatives, GenusSymbol_global_ring.representative), `lattice-genera.neighbour-graph` (own algorithm), `lattice-genera.siegel-weil` (Sage: QuadraticForm.siegel_product). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lattice_genera.py`, `backends/sage_lattice_genera.py` and `backends/python_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U94: T40094
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40094 id = "T40094"
    order = 127
    prerequisites = ["T48004"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to enumerate a genus by neighbours and identify its definite root lattices (`definite-lattices.ade-classification`). Role: leaf. Items: `definite-lattices.ade-classification` (Hecke: root_lattice_recognition). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.204: Reduce a ternary quadratic form and recover a complementary subform
Deliverable: A caller can run `based-quadratic-modules.equivalent` (x²+xy+y² ~ x²−xy+y²) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Reduce a ternary quadratic form and recover a complementary subform”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-quadratic-modules.equivalent`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `based-quadratic-modules.reduce-ternary` (x²+y²+z² is reduced). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U123: T48005
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T48005 id = "T48005"
    order = 128
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40068", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.204. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.204. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40095 uses T40114."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T48005 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U95: T40095
Paths: backends/*_based_quadratic_modules.py, leaves.json, audits/based-quadratic-modules.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40095 id = "T40095"
    order = 129
    prerequisites = ["T48005"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce a ternary quadratic form and recover a complementary subform. Role: leaf. Items: `based-quadratic-modules.equivalent` (Sage: QuadraticForm.is_globally_equivalent_to, QuadraticForm.is_rationally_isometric), `based-quadratic-modules.reduce-ternary` (Sage: QuadraticForm.reduced_ternary_form__Dickson). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.41: Relate reduction and composition of binary quadratic forms to ideals and Pell equations
Deliverable: A caller can run `binary-quadratic-forms.reduce` ((3,7,5) (D = −11) reduces to (1,1,3)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Relate reduction and composition of binary quadratic forms to ideals and Pell equations”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/binary-quadratic-forms.reduce`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `binary-quadratic-forms.composition` (C(−23) ≅ ℤ/3, generated by (2,1,3)), `continued-fractions.pell` (for d = 2 the least solution of x²−2y² = 1 is (3,2)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U96: T40096
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40096 id = "T40096"
    order = 130
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40070", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40071", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40072", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40073", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.41. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.41. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40097 uses T40117; T40098 uses T40117, T40118; T40099 uses T40118, T40119; T40100 uses T40120; T40101 uses T40121."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40096 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U97: T40097
Paths: backends/*_binary_quadratic_forms.py, leaves.json, audits/binary-quadratic-forms.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40097 id = "T40097"
    order = 131
    prerequisites = ["T40096"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to relate reduction and composition of binary quadratic forms to ideals and Pell equations (`binary-quadratic-forms.form`). Role: leaf. Items: `binary-quadratic-forms.form` (Sage: BinaryQF, BinaryQF.principal, BinaryQF.discriminant), `binary-quadratic-forms.to-quadratic` (Sage: BinaryQF.polynomial), `binary-quadratic-forms.fundamental-discriminant` (PARI: isfundamental, coredisc, quaddisc), `binary-quadratic-forms.reduced` (Sage: BinaryQF.is_reduced, BinaryQF_reduced_representatives). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md) names the domain and the method. Answer the requests of each item in `backends/sage_binary_quadratic_forms.py` and `backends/pari_binary_quadratic_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_binary_quadratic_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/binary-quadratic-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/binary-quadratic-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U98: T40098
Paths: backends/*_binary_quadratic_forms.py, leaves.json, audits/binary-quadratic-forms.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40098 id = "T40098"
    order = 132
    prerequisites = ["T40096"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to relate reduction and composition of binary quadratic forms to ideals and Pell equations (`binary-quadratic-forms.reduce`). Role: leaf. Items: `binary-quadratic-forms.reduce` (Sage: BinaryQF.reduced_form, BinaryQF.cycle), `binary-quadratic-forms.automorphs` (PARI: quadunitnorm), `binary-quadratic-forms.to-ideals` (Sage: BinaryQF.form_class), `binary-quadratic-forms.composition` (PARI: qfbcomp, qfbpow, nucomp, nupow). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md) names the domain and the method. Answer the requests of each item in `backends/sage_binary_quadratic_forms.py` and `backends/pari_binary_quadratic_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_binary_quadratic_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/binary-quadratic-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/binary-quadratic-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U99: T40099
Paths: backends/*_binary_quadratic_forms.py, leaves.json, audits/binary-quadratic-forms.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T40099 id = "T40099"
    order = 133
    prerequisites = ["T40096"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to relate reduction and composition of binary quadratic forms to ideals and Pell equations (`binary-quadratic-forms.genera`). Role: leaf. Items: `binary-quadratic-forms.genera` (Sage: TernaryQF.xi), `binary-quadratic-forms.solve` (Sage: BinaryQF.solve_integer), `binary-quadratic-forms.cm-point` (Sage: BinaryQF.complex_point). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md) names the domain and the method. Answer the requests of each item in `backends/sage_binary_quadratic_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_binary_quadratic_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/binary-quadratic-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/binary-quadratic-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U100: T40100
Paths: backends/*_continued_fractions.py, leaves.json, audits/continued-fractions.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40100 id = "T40100"
    order = 134
    prerequisites = ["T40096"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to relate reduction and composition of binary quadratic forms to ideals and Pell equations (`continued-fractions.pell`). Role: leaf. Items: `continued-fractions.pell` (Sage: sage.rings.continued_fraction ContinuedFraction_periodic.period_length). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [continued-fractions](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/continued-fractions.md) names the domain and the method. Answer the requests of each item in `backends/sage_continued_fractions.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_continued_fractions.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/continued-fractions.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/continued-fractions.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U101: T40101
Paths: backends/*_effective_reals.py, leaves.json, audits/effective-reals.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40101 id = "T40101"
    order = 135
    prerequisites = ["T40096"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to relate reduction and composition of binary quadratic forms to ideals and Pell equations (`effective-reals.integer-relation`). Role: leaf. Items: `effective-reals.integer-relation` (Sage: sage.rings.real_mpfr RealNumber.algebraic_dependency, sage.rings.complex_mpfr …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [effective-reals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/effective-reals.md) names the domain and the method. Answer the requests of each item in `backends/sage_effective_reals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_effective_reals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/effective-reals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/effective-reals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.42: Recover invariant lattices and discriminant actions of finite order isometries
Deliverable: A caller can run `equivariant-lattices.invariant` ((U,swap): L^G = ⟨2⟩, L_G = ⟨−2⟩, index 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover invariant lattices and discriminant actions of finite order isometries”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/equivariant-lattices.invariant`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `equivariant-lattices.classify-finite-order` (E8 has one class of f without fixed vectors of order 5: char. poly Φ_5²). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U102: T40102
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40102 id = "T40102"
    order = 136
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40075", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.42. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.42. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40103 uses T40124, T40125; T40104 uses T40125."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40102 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U103: T40103
Paths: backends/*_equivariant_lattices.py, leaves.json, audits/equivariant-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40103 id = "T40103"
    order = 137
    prerequisites = ["T40102"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover invariant lattices and discriminant actions of finite order isometries (`equivariant-lattices.invariant`). Role: leaf. Items: `equivariant-lattices.action` (Oscar: integer_lattice_with_isometry), `equivariant-lattices.invariant` (Oscar: invariant_lattice, coinvariant_lattice, invariant_coinvariant_pair), `equivariant-lattices.centralizer` (Oscar: image_centralizer_in_Oq), `equivariant-lattices.involutions` (Oscar: enumerate_classes_of_lattices_with_isometry). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_equivariant_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_equivariant_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/equivariant-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/equivariant-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U104: T40104
Paths: backends/*_equivariant_lattices.py, leaves.json, audits/equivariant-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40104 id = "T40104"
    order = 138
    prerequisites = ["T40102"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover invariant lattices and discriminant actions of finite order isometries (`equivariant-lattices.classify-finite-order`). Role: leaf. Items: `equivariant-lattices.isotypic` (own algorithm), `equivariant-lattices.invariant-forms` (own algorithm), `equivariant-lattices.hermitian-transfer` (Oscar: hermitian_structure), `equivariant-lattices.classify-finite-order` (Oscar: enumerate_classes_of_lattices_with_isometry, representatives_of_hermitian_type …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_equivariant_lattices.py` and `backends/oscar_equivariant_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_equivariant_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/equivariant-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/equivariant-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.44: Construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps
Deliverable: A caller can run `lorentzian-lattices.chamber` (For U⊥A1(−1), D/ℝ_{>0} is the (2,3,∞) triangle) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/lorentzian-lattices.chamber`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `lorentzian-lattices.vinberg` (U⊥E8(−1), S = {−2}: 10 roots, diagram E10 = T_{2,3,7}), `lorentzian-lattices.cusps` (II_{1,25}: 24 orbits). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U111: T40111
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40111 id = "T40111"
    order = 139
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40081", "dzackgarza/lean-cas-dsl-leaf-contracts#22:T40082", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.44. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.44. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40112 uses T40134; T40113 uses T40135; T40114 uses T40135, T40136; T40115 uses T40136."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40111 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U112: T40112
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40112 id = "T40112"
    order = 140
    prerequisites = ["T40111"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.light-cone`). Role: leaf. Items: `lorentzian-lattices.light-cone` (own algorithm), `lorentzian-lattices.hyperbolic-space` (own algorithm), `lorentzian-lattices.walls` (Oscar: separating_hyperplanes), `lorentzian-lattices.weyl-group` (Oscar: vinberg_algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_lorentzian_lattices.py` and `backends/oscar_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U113: T40113
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40113 id = "T40113"
    order = 141
    prerequisites = ["T40111"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.chamber`). Role: leaf. Items: `lorentzian-lattices.chamber` (Oscar: vinberg_algorithm), `lorentzian-lattices.coxeter-diagram` (Oscar: vinberg_algorithm), `lorentzian-lattices.finite-volume` (own algorithm), `lorentzian-lattices.vinberg` (Oscar: vinberg_algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lorentzian_lattices.py` and `backends/python_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U114: T40114
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T40114 id = "T40114"
    order = 142
    prerequisites = ["T40111"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.cusps`). Role: leaf. Items: `lorentzian-lattices.reflective` (Oscar: vinberg_algorithm), `lorentzian-lattices.cusps` (Hecke: genus_representatives), `lorentzian-lattices.weyl-vector` (Oscar: borcherds_method), `lorentzian-lattices.folding` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lorentzian_lattices.py` and `backends/python_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U115: T40115
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40115 id = "T40115"
    order = 143
    prerequisites = ["T40111"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.gram-example`). Role: leaf. Items: `lorentzian-lattices.gram-example` (Oscar: vinberg_algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.205: Determine the Hermitian genus of a lattice from its sesquilinear form
Deliverable: A caller can run `sesquilinear-forms.hermitian-lattice` (ℤ[i]·½ with xȳ has dual 2ℤ[i]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine the Hermitian genus of a lattice from its sesquilinear form”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/sesquilinear-forms.hermitian-lattice`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `sesquilinear-forms.hermitian-genus` (The genus of ⟨1⟩ over ℤ[i] has one class). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U124: T48006
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T48006 id = "T48006"
    order = 144
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40083", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.205. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.205. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40116 uses T40137."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T48006 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U116: T40116
Paths: backends/*_sesquilinear_forms.py, leaves.json, audits/sesquilinear-forms.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T40116 id = "T40116"
    order = 145
    prerequisites = ["T48006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine the Hermitian genus of a lattice from its sesquilinear form. Role: leaf. Items: `sesquilinear-forms.hermitian-lattice` (Hecke: hermitian_lattice, jordan_decomposition), `sesquilinear-forms.hermitian-genus` (Hecke: genus, genus_representatives, mass, hermitian_genera). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md) names the domain and the method. Answer the requests of each item in `backends/oscar_sesquilinear_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sesquilinear_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sesquilinear-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sesquilinear-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.45: Find a Lagrangian and compute the symplectic reduction
Deliverable: A caller can run `symplectic-modules.lagrangian` (In ℤ², every primitive line is Lagrangian) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find a Lagrangian and compute the symplectic reduction”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/symplectic-modules.lagrangian`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U117: T40117
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T40117 id = "T40117"
    order = 146
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40085", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.45. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.45. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#32: T40118 uses T40140."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T40117 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U118: T40118
Paths: backends/*_symplectic_modules.py, leaves.json, audits/symplectic-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T40118 id = "T40118"
    order = 147
    prerequisites = ["T40117"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find a Lagrangian and compute the symplectic reduction. Role: leaf. Items: `symplectic-modules.lagrangian` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_symplectic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_symplectic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/symplectic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/symplectic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

<!-- itree-task-document:v1:end -->
