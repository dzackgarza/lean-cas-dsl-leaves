# Tasks: Magmas category implementation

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

**Domain:** Include the specified free object on a finite selected generator index and its defining generator, evaluation and map actions. These are native basic construction domains, not enumeration of an infinite object. Finite supplied operation tables and their actual multiplication, homomorphism and map action; use the same operation along the declared forgetful comparison. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T017](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.magmas@0`. **Formal implementer:** [005-catalogue-foundation-and-release T063/T064/T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T063](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T064](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#010-magmas-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#010-magmas-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#010-magmas-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#010-magmas-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#010-magmas-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#010-magmas-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Magmas.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use GAP MagmaByMultiplicationTable/MagmaElement with an explicit selected label-index bijection; preserve the actual table operation. For free magmas use the selected GAP nonassociative tree/word representation and actual generator maps, not a printed-word parser or an associative product.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_010_magmas_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_010_magmas_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For X∈Ob(Sets), m:X×X⟶X, (X,m)∈Ob(Magmas) in the actual total of the binary-operation classifier. For (Y,n), f:X⟶Y satisfying f∘m=n∘(f×f) determines (X,m)⟶_Magmas(Y,n).

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** On{0,1}, use the NAND table0*0=1,0*1=1,1*0=1,1*1=0. It is a total magma and must admit without an associativity assumption; (1*1)*0=1 while1*(1*0)=0. Preserve labelled values through the actual native comparison. Construct free generators a,b and distinguish the trees(a*a)*b and a*(a*b).

**Single-request working case to implement:** `tests/public_contracts/test_010_magmas_v0.py::test_working_constructor`. Submit the two-point NAND table (00,01,10,11)↦(1,1,1,0) as a magma. Retain the admitted magma and its labelled point 1; its actual multiplication gives 1*1=0 without imposing associativity. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_backend.py tests/public_contracts/test_010_magmas_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.magmas@0`, including `clf.sets.binary_operation`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** GAP MagmaByMultiplicationTable(A), MagmaElement(M,i), native product and MultiplicationTable; retain bijection from finite labels to indices. GAP ch.35 documents exact table semantics. A supplied hom's map equation is checked by finite actual operations, not a search for all magma homs. Use native scalar-parent multiplication when forgetting a ring.
  **After:** cas-dsl T172 and formal constructor/input child [T063](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_010_magmas_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_010_magmas_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the admitted finite table with its selected binary operation, compute actual finite product and equalizer with inherited operation, projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T024](../001-sets/tasks.md), [010-magmas T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Relabel0↦u,1↦v and transport the whole table; the supplied bijection is a magma hom in both directions. A map that changes a single required product rejects. Evaluate the two free trees in the NAND target at a=1,b=0 to obtain1 and0, and check generator relabelling/evaluation commutation. Product/equalizer/compatible-relation quotient maps retain their actual finite operations.

**Single-request working case to implement:** `tests/public_contracts/test_010_magmas_v0.py::test_working_action`. Request the free-magma evaluation map a↦1,b↦0 into that NAND magma, and apply it to the actual tree (a*a)*b. Retain the returned target point 1 and multiply by the target point 0, obtaining 1; the evaluation itself is (1*1)*0=0*0=1. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_backend.py tests/public_contracts/test_010_magmas_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.magmas@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T064](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/010-magmas/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_010_magmas_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_010_magmas_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [010-magmas T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete finite tables, free-tree universal maps, selected scalar-induced operations and basic categorical constructions. No associative semigroup representation may collapse the nonassociative control.

**Mandatory release identity control:** implement `tests/public_contracts/test_010_magmas_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_010_magmas_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_010_magmas_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Submit the two-point NAND table (00,01,10,11)↦(1,1,1,0) as a magma. Retain the admitted magma and its labelled point 1; its actual multiplication gives 1*1=0 without imposing associativity. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/gap_backend.py tests/public_contracts/test_010_magmas_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.magmas@0`.
  **After:** T001, T002, the exact formal law/release child
  [T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T017.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T017 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
