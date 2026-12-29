<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks: Bil Wform category implementation

- **Feature:** `031-bil-wform`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Tasks: Bil Wform category implementation
- **Deliverable:** Tasks: Bil Wform category implementation
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 9h

### U01 (T001) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py
- [ ] T001 Bind the native constructors and primitive computations for
  - Acceptance: see spec.md and plan.md

### U02 (T002) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py
- [ ] T002 Connect the arrow actions and public continuations for
  - Acceptance: see spec.md and plan.md

### U03 (T003) — 1h [standard]
Paths: leaves.json, README.md, specs/031-bil-wform/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py
- [ ] T003 Publish and integrate the complete `cat.bil_wform@0`.
  - Acceptance: see spec.md and plan.md

### U04 (T004) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py
- [ ] T004 Bind the native constructors and primitive computations for
  - Acceptance: see spec.md and plan.md

### U05 (T005) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py
- [ ] T005 Connect the arrow actions and public continuations for
  - Acceptance: see spec.md and plan.md

### U06 (T006) — 1h [standard]
Paths: leaves.json, README.md, specs/031-bil-wform/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py
- [ ] T006 Publish and integrate the complete `cat.bil_wform@1`.
  - Acceptance: see spec.md and plan.md

### U10 (T010) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_bilinear_inputs.py
- [ ] T010 Bind the genuine bilinear-map object and its application/admission/evidence, fixed-value (M,b) and variable-value (M,W,b) constructors, and actual carrier/value projections. A formed map has public carrier/value maps (f,α) satisfying α(b(x,y))=b′(f(x),f(y)); fixed-value maps have α=id_W. Read the selected form through its public object API on independently obtained native objects; constructor arguments or a creation recipe cannot supply it.
  - Acceptance: see spec.md and plan.md

### U11 (T011) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_bilinear_inputs.py
- [ ] T011 Return pairing_b(x,y)=b(x)(y), formMap_b:1→Bil_R(M,M;W), quadratic_b(x)=b(x)(x), and restriction along the actual selected inclusion i:N↪M by b(i x)(i y). Execute derived diagonal/restriction expressions through their checked public bodies, with no native route descriptors. Check compatibility for actual formed maps, identity/composition, the fixed-value embedding and the genuine carrier comparison component.
  - Acceptance: see spec.md and plan.md

### U12 (T012) — 1h [standard]
Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_bilinear_inputs.py, README.md, specs/031-bil-wform/tasks.md
- [ ] T012 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  - Acceptance: see spec.md and plan.md
