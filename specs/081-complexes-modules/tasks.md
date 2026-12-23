# Tasks: Chain complexes of modules

**Owner:** a separate native implementer in lean-cas-dsl-leaves. Follow the
[shared task rules](../README.md#implementation-task-rules), this category's
[specification](spec.md) and [native research](research.md). Formal and contract
work uses separate implementers at the exact receiving tasks below.

**Gate:** all full-version tasks require [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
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

**Domain:** Bounded complexes of finite free modules over ℤ and admitted exact fields, and bounded complexes of finitely presented ℤ-modules (including nonfree terms, not only their resolutions). Include the selected finite integral free resolutions and their actual augmentation maps. Admit all differential and chain-map equations on the finite generators of the actual source terms; omitted degrees are zero. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T149](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`Ch(Mod_R)@0`. **Formal implementer:** [009-algebraic-category-catalogue T159/T160/T161](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T159](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T160](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T161](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#081-complexes-modules-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#081-complexes-modules-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#081-complexes-modules-a03). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ComplexesModules.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): homological and cohomological indexing, reversal functor and inverse, signed shifts/cone and tensor/Hom gradings and actual augmentation and derived comparison; general free resolution separate from bounded finite-free supported models The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): the actual image-to-kernel factor j satisfying k∘j=i, its inverse precisely when exact, and the induced quotient/homology maps; class equality is not selected object equality The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use the actual finite generators and relations to validate d²=0, chain maps and homotopies. Homology maps are restriction/descent through selected kernels and quotients; cone/shift accessors use actual biproduct maps and the signed block differential. Factor the actual image inclusion through the actual kernel inclusion; use the existing native kernel/image and lift maps. Check k∘j=i, and check both inverse laws when exact; equality of rank is never exactness. Reindex n↦−n with all actual maps. For cochains C[1]^n=C^{n+1}, differential −d_C, and cone differential (y,x)↦(d_D y+f x,−d_C x). Hom differential is d_D f−(−1)^n f d_C; tensor signs use the actual degree of the first factor. Retain both cone maps and all degreewise comparisons.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_081_complexes_modules_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_081_complexes_modules_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Homological complexes have C_n and d_n:C_n→C_{n−1}, d_{n−1}d_n=0; cohomological complexes have C^n and d^n:C^n→C^{n+1}, d^{n+1}d^n=0. Maps commute degreewise; homotopies have degree +1 (chain) or −1 (cochain), f−g=dh+hd. The index-reversal functor C^n=C_{−n} transports each differential, component and homotopy with inverse reindexing. For cochain shift C[1]^n=C^{n+1}, d_{C[1]}=−d_C; its transported chain convention is C[1]_n=C_{n−1}, d_{C[1]}=−d_C. Compute actual identity, composition, direct sums, shift and reindexing comparisons.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** For homological C2=Z,C1=Z²,C0=Z, take d2=(2,0) andd1=(0,3). Then H1=Z/2 andH0=Z/3 with actual class maps. The chain map with components(×2,diag(2,3),×3) is nonzero but induces zero on these two homology groups. Use an exact pair with selected image and kernel represented by different isomorphic bases; retain the two selected inclusions. Use the selected augmented bounded free model only in its stated locus; general unbounded free resolutions are not mathematically identified with this model.

**Single-request working case to implement:** `tests/public_contracts/test_081_complexes_modules_v0.py::test_working_constructor`. Request H₁ of the prepared homological complex d₂=(2,0),d₁=(0,3) once. Its retained cycle/class map identifies the class of(1,0) as the nonzero order-two point. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_081_complexes_modules_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [025-modules-r T004](../025-modules-r/tasks.md), [025-modules-r T005](../025-modules-r/tasks.md), [026-modules-total T001](../026-modules-total/tasks.md), [048-quotients-modules-r T004](../048-quotients-modules-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `Ch(Mod_R)@0`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** implement the actual selected native routines and comparisons in [research.md](research.md), preserving every required result field. Factor the actual image inclusion through the actual kernel inclusion; use the existing native kernel/image and lift maps. Check k∘j=i, and check both inverse laws when exact; equality of rank is never exactness. Reindex n↦−n with all actual maps. For cochains C[1]^n=C^{n+1}, differential −d_C, and cone differential (y,x)↦(d_D y+f x,−d_C x). Hom differential is d_D f−(−1)^n f d_C; tensor signs use the actual degree of the first factor. Retain both cone maps and all degreewise comparisons.
  **After:** cas-dsl T172 and formal constructor/input child [T159](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_081_complexes_modules_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_081_complexes_modules_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Homological complexes have C_n and d_n:C_n→C_{n−1}, d_{n−1}d_n=0; cohomological complexes have C^n and d^n:C^n→C^{n+1}, d^{n+1}d^n=0. Maps commute degreewise; homotopies have degree +1 (chain) or −1 (cochain), f−g=dh+hd. The index-reversal functor C^n=C_{−n} transports each differential, component and homotopy with inverse reindexing. For cochain shift C[1]^n=C^{n+1}, d_{C[1]}=−d_C; its transported chain convention is C[1]_n=C_{n−1}, d_{C[1]}=−d_C. Compute actual identity, composition, direct sums, shift and reindexing comparisons.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T005](../025-modules-r/tasks.md), [026-modules-total T002](../026-modules-total/tasks.md), [028-subobjects-modules-r T005](../028-subobjects-modules-r/tasks.md), [048-quotients-modules-r T005](../048-quotients-modules-r/tasks.md), [081-complexes-modules T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For the nonpositive free cochain model Z --×2→ Z augmented toZ/2, retain mod2 on degree0 and its nonzero class. Degreewise extension toF2 has zero differential and two nonzero homology degrees; extending only H0 would lose one. Cone differential uses(d_D y+f x,-d_C x), with actual inclusion/projection. Compute j from k∘j=i and both inverse equations on the actual selected endpoints; use the induced homology quotient maps, including a nonexact pair. Compare class equality separately from selected representatives. Reindex a nonzero differential and homotopy to cochain and back; compare degrees and original maps. Check the signed cone differential, its inclusion and projection and the resulting comparison to the derived triangle, along with signed tensor/Hom differentials on the admitted bounded finite-free domains.

**Single-request working case to implement:** `tests/public_contracts/test_081_complexes_modules_v0.py::test_working_action`. Apply H₁ to the prepared chain map(×2,diag(2,3),×3) once. Its returned map sends that nonzero order-two class to0; no separate H₀ computation belongs to this focus. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_081_complexes_modules_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `Ch(Mod_R)@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T160](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/081-complexes-modules/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_081_complexes_modules_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_081_complexes_modules_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [081-complexes-modules T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Keep full bounded free and presented terms, supplied homotopies, signed tensor, cone and resolution controls. Reject noncycle/d²/chain failures, a nonfree complex as a free resolution, and zero augmentation. The exact augmentation cone is acyclic but admits no contraction that would split Z→Z/2; acyclicity is not a chain equivalence. Compute j from k∘j=i and both inverse equations on the actual selected endpoints; use the induced homology quotient maps, including a nonexact pair. Compare class equality separately from selected representatives. Reindex a nonzero differential and homotopy to cochain and back; compare degrees and original maps. Check the signed cone differential, its inclusion and projection and the resulting comparison to the derived triangle, along with signed tensor/Hom differentials on the admitted bounded finite-free domains.

**Mandatory release identity control:** implement `tests/public_contracts/test_081_complexes_modules_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_081_complexes_modules_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_081_complexes_modules_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request H₁ of the prepared homological complex d₂=(2,0),d₁=(0,3) once. Its retained cycle/class map identifies the class of(1,0) as the nonzero order-two point. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_081_complexes_modules_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `Ch(Mod_R)@0`.
  **After:** T001, T002, the exact formal law/release child
  [T161](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T149.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T149 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
