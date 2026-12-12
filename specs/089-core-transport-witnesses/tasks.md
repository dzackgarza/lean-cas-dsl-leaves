# Tasks: native core transport witnesses

All tasks are assigned to a separate implementer in **lean-cas-dsl-leaves**.
The mathematical and contract implementers are distinct owners. The task
list is an implementation obligation, not evidence of implementation.

Before any unit's first actual setup/build/check, consume AI000 T001 and
QC000 T009's published selected-core recorder/publication tuple under the sole
[feedback specification](../000-feedback-loop/spec.md). The separate AI/QC
implementers supply it from existing native fixtures, independently of these
tasks. leaves000 T001 integrates the same route while the first real port/harness
is developed; its full consumer acceptance is not a prerequisite to preparing
that port. No first-run constituent observation may be deferred. Full-profile
followthrough remains with its existing later owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_core_transport.py

**Exact semantic case to implement:** `tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps`.

For arbitrary total finite f:X→Y and g:Y→Z built through the public graph API, invoke id_X, f and g∘f on actual public points and check (g∘f)(x)=g(f(x)) with the exact X,Y,Z endpoints. Include X=∅ and a native-produced finite object with no retained DSL initializer. A selected isomorphism must satisfy both inverse equations; a wrong domain of equal cardinality must reject. The generic Arrow public projections must return their actual square component maps. The fixed-coslice boundary and selected-sum fixture are checked in T002 after its sum/cotupling primitives exist.

**Commit check:** `just test-commit` plus the task's actual boundary/invocation acceptance below.
**Milestone push check:** `just test-push`; T006 additionally requires both exact native-release checks below.

- [ ] T001 [US1] Bind finite objects and arbitrary total finite maps to existing
  native routines through the generated public interface. Include empty and
  singleton domains, arbitrary labels, evaluation, identity, composition and
  the actual finite-domain access demanded by the source API. Include public
  finite extent/count, selected finite isomorphisms with both inverse
  conditions, the finite-cardinal constructor and cardinality action on
  isomorphisms for the existing first-call regression. Reuse native values returned by other computations. **After:** cas-dsl T161's independently fixed
  literal C01–C09/C13–C14 source, formal 010 T001/T011 and
  completed contract002 T001 signatures and T007's usable sole
  `cas-computation/3` generic binding. Contract002 T002/T003's real native
  conformance follows this leaf work; it is not a prerequisite to its producer.
  Keep direct primitive calls and reject v2 residual-method/raw-receiver forms.
  **Acceptance:**
  every admitted source object supports the same public methods, including a
  returned object with no saved DSL constructor arguments. **Consumer:**
  contract002 T002/T003, then cas-dsl T162/T164–T165.
  Record the independent source's fixed revision as the prerequisite; the
  separate leaf implementer must not receive its protected contents, fixtures
  or expectations and works only from the public mathematical/native inputs.
  Bind already generic parameterized arrow-domain and square-component
  accessors wherever initial checked bodies need them; later formal T010's
  FinPointed instance must run from this same initial primitive closure.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_core_transport.py

**Exact semantic case to implement:** `tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations`.

For actual public a:X→Z,b:Y→Z, call [a,b]:S(X,Y)→Z and subsequently evaluate [a,b]∘inl=a and [a,b]∘inr=b. Dually check fst∘⟨c,d⟩=c and snd∘⟨c,d⟩=d for c:W→X,d:W→Y. Exercise both empty-factor cases and nonidentity maps. Repeated parameterized constructions must preserve these equations at the selected endpoints using the public comparisons, without extracting a cone from a carrier.

**Commit check:** `just test-commit` plus the task's actual boundary/invocation acceptance below.
**Milestone push check:** `just test-push`; T006 additionally requires both exact native-release checks below.

- [ ] T002 [US1] Bind singleton, finite coproduct and finite product primitives with
  their actual injections, projections, copairings and pairings, using existing
  native routines from Sets/FiniteSets research. This task checks the primitives
  by ordinary public calls. The declared S.map/P.map actions subsequently
  execute through the common evaluator's checked public derivations at
  cas-dsl T163/T165/T167; they require no new native forwarding port and their
  later evaluator execution is not a prerequisite to these primitive providers.
  Expose the exact parameterized S(X,Y)/P(X,Y) APIs fixed by formal T002/T006.
  Source and target parameters come from the source map's public APIs; no
  injection or projection is recovered from an arbitrary pointed result.
  **After:** T001, formal 010 T002/T006, contract002 T001 signatures and
  the complete generic binding T007. **Acceptance:** returned arrows have their actual
  endpoints and remain callable in subsequent invocations; empty inputs and
  nonidentity maps use those same public primitives. No leaf-specific
  free-pointing or diagonal forwarding port is introduced. **Consumer:**
  cas-dsl T165/T167.
  Repeated parameterized construction calls preserve actual checked endpoints
  by the formal public comparisons on this initial representation. T004 owns
  the corresponding cross-representation checks after these providers exist;
  its later completion is not this task's prerequisite.
  Include actual q:{0,1}→X arrows and commuting maps for the fixed coslice
  route-comparison control. Its object/arrow/projection API uses these public
  finite arrows and formal T007/T008; no new coslice-specific primitive solver
  or full category-version completion is introduced.
  Its separating control is assembled through initial public calls:
  K=S(1,1), i0/i1 its injection points, X=S(K,1), q=inl(K,1), z=inr(K,1)
  and e=[q,q∘i0]. Bind no precomputed fixture or hidden enumeration port.
  Bind and check this fixed finite coslice boundary here, after the required
  sum/cotupling primitives are usable. Its route-family comparison remains
  cas-dsl T166's common-consumer acceptance after T003's pointed constructors.

### Unit 3: T003

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_core_transport.py

**Exact semantic case to implement:** `tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps`.

Construct Pointed.mk(S(X,1),inr(X,1)) from actual previous public results. Its point argument and selected-point accessor have type 1→S(X,1), exactly formal010 T003/T011. For star=id₁ the composite inr∘star is this same global point. The singleton element unitElt is used only in public application. An element-taking realization consumes the formal public equivalence h↦app(h,unitElt), its inverse a↦constant(a), both inverse laws and naturality; it does not relabel an element as a morphism. The public underlying and selected-point APIs return these actual typed values up to their declared public comparisons. For a supplied f:X→Y, assemble h=[inl_Y∘f,inr_Y] by ordinary public composition and copairing, check h∘inr_X=inr_Y, and invoke the resulting pointed map. This is direct primitive conformance; the checked S.map/F body is later common-evaluator acceptance. Two distinct marks on one carrier remain distinct, and a non-point-preserving map is rejected even when its carrier endpoints fit.

**Commit check:** `just test-commit` plus the task's actual boundary/invocation acceptance below.
**Milestone push check:** `just test-push`; T006 additionally requires both exact native-release checks below.

- [ ] T003 [US1] Bind the pointed object/map constructor and guaranteed public
  underlying-carrier, selected-point and underlying-map APIs at the admitted
  finite domain. **After:** T001–T002, formal 010 T003–T005/T008 and the complete
  contract002 T001/T007 signatures/binding. **Acceptance:** the target constructor accepts exactly the public
  coproduct carrier and global point inr(X,1):1→S(X,1);
  different selected marks on one carrier remain distinct;
  maps use the declared point-preservation admission and exact endpoints.
  No class ancestry, defaults or historical constructor fields supply the mark.
  **Consumer:** cas-dsl T164–T166.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_core_transport.py

**Exact semantic case to implement:** `tests/public_contracts/test_core_transport.py::test_cap_representation_comparisons`.

Run the same constructor/map cases with the separately implemented labelled CAP path. For each supplied public comparison a:X→X′ and its inverse, check both inverse equations and a_Y∘f=f′∘a_X; for sum and product comparisons check commutation with both injections or projections and the selected point. Include arbitrary labels and an empty carrier. No assertion may derive a comparison from FinSetNC order, native identity, serialization or equal cardinality.

**Commit check:** `just test-commit` plus the task's actual boundary/invocation acceptance below.
**Milestone push check:** `just test-push`; T006 additionally requires both exact native-release checks below.

- [ ] T004 [US2] Bind the independent labelled GAP/CAP FinSets implementation
  selected in `research.md`, using its pinned actual finite maps, singleton,
  selected products/coproducts and given-apex legs/mediators through the
  existing GAP/libgap process boundary. Supply the whole admitted finite
  public interface, including the actual pointed constructor/underlying
  singleton arrow and point-preserving maps, and a native-result construction
  with no retained initialization recipe. A separate native author prepares
  compatible CAP package dependencies outside focused/hook gates and exposes
  the same generated primitive signatures. **After:** T001–T003, contract 002 T003 and
  cas-dsl T168's frozen baseline for the unchanged-source trial. Independent
  author preparation may precede the freeze in isolation, without exposing its
  implementation or new declarations to the initial baseline consumer/pin.
  **Acceptance:** ordinary public API compositions cross the implementation
  boundary without private conversions or representation-aware functor code.
  Actual public label-preserving comparisons satisfy both inverse laws and
  commute with every compared map, each sum injection, each product projection
  and the selected point. No private FinSetNC order, native-object equality,
  serialization or cardinality establishes those equations. Arbitrary labels,
  empty/singleton carriers and arbitrary total finite maps remain admitted;
  the separate author neither narrows that domain nor calls the initial Sage
  set implementation under a new manifest name. **Consumer:** cas-dsl T169.

### Unit 5: T005

Paths: README.md, :(glob)specs/089-core-transport-witnesses/**, :(glob)records/timing/**, tests/public_contracts/test_core_transport.py

**Exact semantic case to implement:** `tests/public_contracts/test_core_transport.py::test_frozen_public_extensions`.

On the unchanged baseline binding, invoke the formal extension diagonal and check fst∘Δ_X=id_X=snd∘Δ_X. Invoke the exact source-composed diagonal D:Arrow(FinPointed)→Arrow(FinPointed): an arrow a:A→B maps to δ_A:A→Ppt(A,A), and a commuting square (u,v) maps to (u,Ppt.map(u,u)); check its square equation and identity/composition through the initial generic public Arrow APIs. Also invoke the exact arrowIdentityComparison component and check its left/right identity maps. Ppt is the selected pointed product, distinct from the finite-set product P. The exact-reference cardinality slot succeeds and the unresolved method/functor shared-head control fails before a native call. Canonical old action/component requests fail before dispatch; no new native forwarding port or edit to the frozen primitives is allowed.

**Commit check:** `just test-commit` plus the task's actual boundary/invocation acceptance below.
**Milestone push check:** `just test-push`; T006 additionally requires both exact native-release checks below.

- [ ] T005 [US2] Complete public-only invocation and return the exact candidate
  revision to the independent cas-dsl integration implementer. Exercise real
  framed calls and returned maps using only the accepted declarations and
  public binding. **After:** T001–T004, cas-dsl T168's frozen baseline, the
  formal 010 T009/T010 extension declarations and final T012 release, and
  contract 002 T005. **Acceptance:** the consumer's frozen diagonal and Arrow(FinPointed)
  extensions require no accommodation in existing leaves; failures and scope
  release do not invent a value, domain or operation. The initial generic
  arrow-domain/square-component closure already suffices for T010; a new
  native port cannot be hidden in the later FinPointed instance. Do not import the
  consumer's acceptance fixtures or expected answers. **Consumer:**
  cas-dsl T169–T170.
  Consume formal010 T008/T011's actual method/functor alias controls through
  the public binding: an exact-reference slot reaches its correct primitive;
  an unresolved shared-head alias is rejected by the common consumer before
  any native invocation. The leaf does not implement a Lean-name dispatcher
  or a provider-specific alias choice.
  The common consumer must reject old recursive action/component execution
  requests before calling this leaf, while the formal owner's corresponding
  derived free-pointing action and T010/T012 `arrowIdentityComparison FinPointed`
  identity-square component succeed through the initial generic primitives.
  This does not prohibit a genuine public category/functor parameter at an
  independently declared primitive signature.

### Unit 6: T006

Paths: leaves.json, README.md, :(glob)specs/089-core-transport-witnesses/**, :(glob)records/timing/**, tests/public_contracts/test_core_transport.py

**Exact semantic cases to implement:**

- `tests/public_contracts/test_core_transport.py::test_witness_release_candidate`:
  re-run all five exact owner-local public cases using the actual native
  candidate with the published contract and formal revisions. Complete its
  finite object/map/constructor/composition, representation/extension and
  lifetime conformance before native publication. Record the exact candidate
  implementation, manifest and upstream tuple. Independent cas-dsl protected
  answers are not inputs to these public native cases.
- `tests/public_contracts/test_core_transport.py::test_published_witness_tuple`:
  after ordinary native publication, a fresh public consumer pins the actual
  published native manifest/revision and the same contract/formal tuple,
  verifies their identity with the qualified candidate, and repeats all five
  public cases. An unpublished candidate or a framing-only peer cannot close
  this publication check. The complete independent cas-dsl C01–C14 consumer
  follows this native release; its completion is not a prerequisite here.

**Commit check:** `just test-commit` and
`pytest tests/public_contracts/test_core_transport.py::test_witness_release_candidate`
through the repository's actual selected native environment.
**Milestone push check:** `just test-push`, then
`pytest tests/public_contracts/test_core_transport.py::test_published_witness_tuple`
against the actual published revision in that environment.

- [ ] T006 [US3] Complete the native candidate conformance, publish the exact
  admitted witness restriction and compatible implementation revision, then
  complete the fresh published-tuple check above. Use formal010 T012 and
  published contract002 T006.
  **After:** T001–T005, published contract002 T006 and successful candidate
  execution. Contract publication is a strict prerequisite of this native
  publication; the native task never waits for cas-dsl T172.
  **Acceptance:** both exact cases pass at their stated boundaries, with the
  entire owner-local finite object/map/constructor/composition and lifetime
  conformance preserved. The published implementation/manifest is the tested
  candidate and uses the exact published upstream tuple. The separate cas-dsl
  T172 implementer pins it and completes every unchanged independent global
  acceptance. No full existing category version is advertised on skeleton
  evidence. **Consumer:** cas-dsl T172; subsequent full-version mathematics
  starts only after that gate.


## Exact external tasks

- [Formal feature 010](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/tasks.md): T001–T012.
- [Contract feature 002](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/002-core-functorial-transport/tasks.md): T001–T007; T007 supplies the initial usable binding.
- [Cas-dsl core T160–T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
