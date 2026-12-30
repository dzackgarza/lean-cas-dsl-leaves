# Tasks: Cardinals category implementation

> **These tasks are not implemented from this file.** The work on this category is in the generated tasks of the features [094](../094-version-2/spec.md), [095](../095-version-3/spec.md), [096](../096-version-4/spec.md) and [097](../097-version-5/spec.md), one task for each group of catalogue items. The records below are kept because they name the engine routines, the bindings and the hand-computed cases of this category, which a generated task uses as its source. The old tasks of the other repositories that they cite are listed with their successors in [earlier-task-records.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md) of cas-dsl and in the files `replaced-tasks.md` of lean-categories.

**Owner:** a separate native implementer in lean-cas-dsl-leaves. Follow the
[shared task rules](../README.md#implementation-task-rules), this category's
[specification](spec.md) and [native research](research.md). Formal and contract
work uses separate implementers at the exact receiving tasks below.

**Gate:** all full-version tasks require [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The [minimal witness](../089-core-transport-witnesses/tasks.md) does not close
these tasks. Reuse valid code; a wholly formal/derived interface needs no
fabricated native port. Each version owes every API row through that version
on that port's declared admitted inputs, plus the per-port extensions
explicitly required by the version, not only the operations named below.

## Version tasks

The independently fixed inputs and expected equations below are authored
planning requirements, not observed native outputs or protected CAS fixtures.
The assigned implementer writes each named ordinary public-contract case
before its affected native implementation, then runs that exact node through
feature000 T001's existing focused route and the actual registered process.
The fixed samples separate wrong endpoints, maps and admission decisions;
they do not prove the unbounded declared domain. The selected algorithm and
binding correspondence must establish that complete domain as specified below.
Complete version qualification stays at the release milestone, while each
working-step command selects only its fixed case on the prepared tuple.

## Version 0

**Domain:** Discrete Cardinal category with finite values, as in Foundation/Cardinality and lit.cardinals. Exact arbitrary natural-size literals and equality of their denotations. Include the finite restriction of cardinal exponentiation (the actual Pow Cardinal Cardinal instance) (including 0^0 as 1) as required for cardinality of power objects; establish its actual typed map and admission upstream. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T006](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.cardinals@0`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T386/T387/T388](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md).
Its separate constructor/input task is [T386](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md),
map/action task is [T387](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md), and full-law release task is
[T388](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Cardinals.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use arbitrary-precision Sage ZZ for the existing finite-cardinal representation and exact arithmetic, preserving its declared cardinal type. The natural constructor is admitted only for nonnegative inputs.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_003_cardinals_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_003_cardinals_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: A finite cardinal κ has the Fin(n) representative for the unique natural observation n with card Fin(n)=κ; an isomorphism to a supplied representative X requires a selected point of its enumeration fibre.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** Construct finite0,1,3 and2^100 as cardinal objects; reject-1. Require0+3=3,0·3=0,2^100 unchanged by serialization, and the nullary sum/product to be0/1.

**Single-request working case to implement:** `tests/public_contracts/test_003_cardinals_v0.py::test_working_constructor`. Construct finite cardinal3; use the returned object in finite addition0+3. Actual result is cardinal3 with its equality arrow. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_003_cardinals_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.cardinals@0`, including `lit.cardinals`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Sage ZZ arbitrary-precision values for finite cardinal data, exact product/sum/power. Use the existing finite_cardinal encoding (not a standalone integer type). python-flint fmpz and native Rust bigint can perform the same arithmetic, but would not reduce adapter work in the shared Sage domain.
  **After:** cas-dsl T172 and formal constructor/input child [T386](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_003_cardinals_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_003_cardinals_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: CardinalsToCardinalities : Disc(Cardinal)⥤Cardinalities, ⟨κ⟩↦κ, and the actual equality arrow maps to the corresponding inequality arrow.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [003-cardinals T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Invoke finite addition/multiplication/exponentiation at their declared argument objects:0^0=1,0^3=0,3^0=1 and2^3=8. Carry actual equality arrows in the discrete cardinal category and reject a non-equality arrow between2 and3.

**Single-request working case to implement:** `tests/public_contracts/test_003_cardinals_v0.py::test_working_action`. Apply finite exponentiation2^3; reuse returned cardinal8 in8+0. Both results are8: there are eight maps Fin3→Fin2. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_003_cardinals_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.cardinals@0`, including `fun.cardinals.to_cardinalities`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T387](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/003-cardinals/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_003_cardinals_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_003_cardinals_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [003-cardinals T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Check arbitrary-precision results beyond machine-word range and all finite cardinal constructor/arithmetic domains. A machine integer overflow, generic integer result or Infinity token does not satisfy the interface.

**Mandatory release identity control:** implement `tests/public_contracts/test_003_cardinals_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_003_cardinals_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_003_cardinals_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct finite cardinal3; use the returned object in finite addition0+3. Actual result is cardinal3 with its equality arrow. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_003_cardinals_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.cardinals@0`.
  **After:** T001, T002, the exact formal law/release child
  [T388](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T006.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T006 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Extend the literal/data domain to aleph0, the specified finite/countable arithmetic, the continuum cardinal 2^aleph0 arising from mapping objects, and comparisons within this domain. No arbitrary uncountable arithmetic is implied. A named infinite carrier must supply the actual cardinal rather than a generic infinity tag; the target ordered category is Cardinalities. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T008](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.cardinals@1`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T389/T390/T391](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md).
Its separate constructor/input task is [T389](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md),
map/action task is [T390](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md), and full-law release task is
[T391](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#003-cardinals-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Cardinals.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Carry the exact formal named ℵ₀ and2^ℵ₀ objects with their admitted arithmetic/comparisons; Sage Infinity is not their identity. Finite inversion is available only after finiteness admission.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_003_cardinals_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_003_cardinals_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: The literal ℵ₀ denotes ⟨Cardinal.aleph0⟩∈Ob(Cardinals). Extend actual equality and the preceding functor to this object and finite cardinal objects.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [003-cardinals T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Construct finite3,ℵ₀ andc=2^ℵ₀ as distinct public objects. Require3+ℵ₀=ℵ₀,3·ℵ₀=ℵ₀,0·ℵ₀=0,ℵ₀^0=1,2^ℵ₀=c and0^ℵ₀=0 on the specified expressions.

**Single-request working case to implement:** `tests/public_contracts/test_003_cardinals_v1.py::test_working_constructor`. Construct the named ℵ₀ object; use it in 0·ℵ₀. The actual result is finite zero, with empty Cartesian product carrier Fin0×N; it is not a generic infinity tag. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_003_cardinals_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.cardinals@1`, including `lit.cardinals`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Carry the formal ℵ₀ and 2^ℵ₀ objects and apply their declared exact cardinal arithmetic/comparisons for the admitted expressions. Sage Infinity is insufficient to distinguish these cardinals. The finite-cardinal inverse is used only after finiteness; no arbitrary infinite-cardinal arithmetic library is assumed.
  **After:** cas-dsl T172 and formal constructor/input child [T389](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_003_cardinals_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_003_cardinals_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For admitted finite cardinals and ℵ₀, finite sums/products use the cardinal of the corresponding coproduct/product. Handle zero factors and the empty family exactly. For the named continuum expression define κ=2^ℵ₀ by the actual cardinal exponentiation. The named cardinalities of ℝ, ℂ, ℂ−ℚ and 𝒫(ℕ) compare to κ through their formal cardinality theorems; the primes have cardinal ℵ₀. These are formal invariant computations, not enumeration or a decision procedure for arbitrary cardinal equality.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [003-cardinals T002](tasks.md), [003-cardinals T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Invoke the source-specified finite/countable/continuum comparison and arithmetic maps, retaining their exact admitted expressions. A request to convertℵ₀ to a finite natural rejects; finite3 still converts through its actual witness.

**Single-request working case to implement:** `tests/public_contracts/test_003_cardinals_v1.py::test_working_action`. Apply3+ℵ₀, then reuse its returned ℵ₀ in3·ℵ₀. Both are ℵ₀: finite prefix shifts N by3; (i,n)↦3n+i bijects Fin3×N with N. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_003_cardinals_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.cardinals@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T390](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/003-cardinals/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_003_cardinals_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_003_cardinals_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [003-cardinals T003](tasks.md), [003-cardinals T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete exactly the named cardinal expressions in the version. Neither equality of printed Infinity values nor an unrestricted infinite-cardinal-order heuristic can decide an unsupported expression.

**Mandatory release identity control:** implement `tests/public_contracts/test_003_cardinals_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_003_cardinals_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_003_cardinals_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the named ℵ₀ object; use it in 0·ℵ₀. The actual result is finite zero, with empty Cartesian product carrier Fin0×N; it is not a generic infinity tag. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_003_cardinals_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.cardinals@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T391](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T008.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T008 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
