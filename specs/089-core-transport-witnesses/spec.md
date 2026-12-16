# Minimal native witnesses for compositional functorial transport

**Status:** required implementation. **Priority:** before substantive downstream
category work. The [cas-dsl core gate](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate), T172,
requires this native witness as well as the actual common kernel and formal
proofs. A separately commissioned leaf implementer works in this repository.
Authority: [#11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11)

## User Scenarios & Testing

These are required observations of the complete core milestone. None alone
authorizes broad downstream implementation or completion of a full category version.

### User Story 1 — Constructor-bearing transport (Priority: P1)

A mathematical user constructs the pointed image of a finite object, maps a
nonidentity arrow, composes maps, and continues with product projections and
pairing through public operations. A native leaf author supplies only the declared primitives.

**Why this priority:** it demonstrates the mechanism required before downstream mathematics.
**Independent test:** the separate cas-dsl consumer executes the actual object,
arrow, composition and continuation path through the published interfaces.
**Acceptance scenarios:** public source API outputs fill every target constructor
input; a native-produced source works without a saved initializer; a missing
guaranteed source operation cannot be supplied by an ancestry or recipe fallback.

### User Story 2 — Extend the frozen core (Priority: P1)

A separate author supplies a real second native representation, and the formal
owner supplies the diagonal operation and Arrow(FinPointed) source on extension
pins. The trials consume cas-dsl T168's frozen initial baseline. Isolated author
preparation may occur earlier without exposing the extensions to that baseline.

**Why this priority:** the same public mechanism must support new computations
without special forwarding edits to the frozen implementation.
**Independent test:** run the new representation and both extensions through
the unchanged common core and existing primitive bindings.
**Acceptance scenarios:** selected endpoints use formal public comparisons;
no injection is recovered from F(X); no product cone is inferred from an
arbitrary pointed carrier; the two marked points on one carrier remain distinct.

### User Story 3 — Consume the compatible release (Priority: P1)

The cas-dsl implementer pins the actual formal, contract and native revisions
that completed the witness, then implements the existing downstream versions
in their declared dependency order.

**Why this priority:** a published signature or one example cannot release the
larger mathematical work before the complete core behaves correctly.
**Independent test:** run the complete core acceptance on the pinned tuple.
**Acceptance scenarios:** returned maps remain usable through their declared
lifetime; invalid scopes and dependent endpoints reject; the release advertises
only the exact witness restriction and requires T172 before full versions.

### User Story 4 — Qualify the post-B additive tuple (Priority: P1)

After cas-dsl T182 freezes the final compatible base B and cas-dsl T183 fixes
the protected sources, independent authors' C16 derived construction and C17 new
source category become a public formal and contract input. A separate native
implementer adds only the genuine new-source primitive obligations and publishes
the additive native tuple. A separate final-tuple verifier checks that the final
published tuple retains the exact tested base plus only the allowed additions.

**Why this priority:** frozen-core extensibility must also be tested with
independently chosen post-freeze mathematics, not only disclosed fixed witnesses.
**Independent test:** execute both independently chosen trials through the real
checked runtime and public session on the additive tuple, and inspect the actual
published formal/contract/native tuple identities against the frozen base and
the allowed additive releases.
**Acceptance scenarios:** C16's new derived construction on old eligible objects
adds no native primitive and runs through generic execution; C17's new source
obtains inherited operations by generic structural transport and only its
genuine new primitive obligations are implemented with no accommodation changes
to the frozen base or old consumers; any relevant change to the tested base or
mechanism invalidates independence and requires corrected qualification, a fresh
freeze and fresh independent choices/source fixation.

### Edge Cases

Empty FinSets, distinct marks on one carrier, non-preserving pointed maps,
nonidentity and composable maps, independent native-produced objects, expired
or foreign scopes, missing implementations, and the fixed coslice's agreeing
carrier routes and disagreeing pointed routes are all required controls. The
post-B qualification additionally covers a new derived operation with no new
primitive, a new source with only genuine primitive obligations, an additive
manifest over the exact frozen base, and stale/mismatched tuple identities that
must be rejected as invalid independence evidence.

## Exact purpose and domain

Supply real computations for the smallest declared finite interfaces that
exercise public-API functorial transport. The [formal owner](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/spec.md)
defines FinSet, finite PointedSets, free pointing, forgetting, product and
their complete object and arrow actions. Free pointing constructs X coproduct
the singleton, composes its public injection with the public singleton point,
and feeds that point and carrier to the public pointed constructor. Its map action uses
the public coproduct map. Forgetting reads the public underlying object/map;
product uses public pairing and projections. These are compositions of public
mathematical APIs, evaluated generically by cas-dsl.

The sum and product APIs are parameterized: S(X,Y) with inl/inr and copairing,
and P(X,Y) with projections and pairing. F(f) obtains its X/X' parameters from
f's public source/target APIs and calls S.map(f,id_1) at the selected endpoints.
It never recovers sum injections from F(X). A pointed product uses the public
underlying objects of its two arguments; an arbitrary pointed object does not
carry a product cone. Repeated uses refer to the same selected mathematical
construction, through formal public comparisons when native representations
differ, without a saved initializer or equality of resource handles.

Implement native primitives with existing engine routines selected from
[Sets research](../001-sets/research.md), [FiniteSets research](../005-finite-sets/research.md)
and [PointedSets research](../062-pointed-sets/research.md). No leaf authors the
functor's mathematical derivation. No source leaf forwards target methods.
No leaf exports an ancestor payload, original constructor argument bag,
remembered recipe or transport packet. Native objects and actual maps may
remain live under the shared contract's resource handles; all mathematical
access is through the guaranteed public source interface.

Fixed functor parameters are declared public values. A source-dependent choice
cannot be supplied privately for each invocation to repair a missing API on
the advertised whole source category. The formal owner must establish the
guaranteed source operation and its actual domain before the native binding.

Admit arbitrary finite labels, empty FinSets, singleton sets, all total finite
maps, and selected points of finite nonempty carriers with point-preserving
maps. The initial finite Core(Sets)/Cardinals regression also uses the public
finite-extent/count API, selected finite isomorphisms with both inverse
conditions, the finite-cardinal constructor and the cardinality action on
isomorphisms. This is a bounded core domain, not completion of either broader
category version. The witness includes nonidentity maps, composable maps, and native
results that were not created by the DSL's initial constructor. It must not
recognize particular fixture inputs. The pointed interface distinguishes
different selected points on the same carrier. A caller cannot recover a
missing point by choosing a default or retrieving construction history.

Include the initial fixed coslice K↓FinSet, K={0,1}, for the formal route
comparison control. Its public source arrow q:K→X, target carrier, evaluations
q(0)/q(1) and commuting maps use the same actual finite-map primitives. The
generic public category construction supplies the coslice interface; no full
Coslice(Sets) version or new native algorithm is claimed. The carrier routes
and the distinct pointed routes remain exactly those selected by the formal
owner, with no fixture-specific native shortcut.
Construct the separating control through those initial APIs: K=S(1,1),
i0/i1 its injection points, X=S(K,1), q=inl(K,1), z=inr(K,1), and
e=[q,q∘i0]. The repeated public sum supplies the actual selected endpoints;
no precomputed fixture or private enumeration defines them.

The final-core qualification successors extend this same owner after the
compatible base is fixed. Contract002 T008 exercises the C10 mixed-engine typed
continuation before contract002 T006 publication and cas-dsl T182's freeze of
the final compatible base B. After B is frozen, independent authorities choose
C16's new derived construction and C17's new source category; cas-dsl T183 fixes
the protected sources. The formal010 post-B additive public publication and
contract002 T009 additive frozen-interface projection/conformance provide the
public inputs to T007. The native implementer receives only those public
interfaces and contract projections, never protected C16/C17 source, fixtures or
expected answers. T007 implements only the genuine new-source primitive
obligations on the admitted C17 interface and publishes an additive native tuple
over the exact frozen base without accommodation edits to the base, old leaves,
kernel, contract or consumers. T008 independently verifies the final published
formal/contract/native tuple retains the exact tested base plus only the allowed
post-B additions. A relevant change to the tested mechanism, mathematical
meaning, selection, invocation, retention, providers or consumers invalidates
independence and requires corrected qualification, a fresh freeze and fresh
independent C16/C17 choices and source fixation. Previously disclosed fixed
controls remain mandatory regressions but do not establish fresh choice.

## Requirements

### Functional Requirements

- **FR-001:** Public constructor inputs are outputs of other public APIs at their exact
   dependent types, including the actual endpoints of all returned arrows.
- **FR-002:** The formal free-pointing and forgetting composites execute through the
   common kernel with object and arrow actions, identities and composition.
- **FR-003:** Product projections and a returned mediator can be used in subsequent
   public calls. The kernel interprets the derived construction without a
   new derived-operation port or a pointed-specific duplicate solver.
- **FR-004:** A native-produced object and a second native representation use the same
   interface, without importing private data from the source implementation.
- **FR-005:** The formal owner's new diagonal operation and Arrow(FinPointed) source
   extension work with unchanged existing leaves. Their actual square maps
   and selected endpoints remain accessible through the initial generic
   public API closure; the later instance adds no hidden native port.
- **FR-006:** Protocol failure, missing implementation and lifetime behavior retain the
   declared interface and do not change mathematical availability.
   Consume the exact generated public references. When a method and its attached
   functor share a Lean declaration head, the common consumer rejects unresolved
   reference aliasing before native invocation. A leaf does not choose an alias
   by name, equal type, priority or whichever provider is installed.
- **FR-007:** After the final compatible B freeze (cas-dsl T182) and independent
   C16/C17 choices, consume only the published public formal post-B additive
   declarations and the unchanged contract002 T009 typed projection/conformance.
   T007 implements only genuine new-source primitive obligations; C16's derived
   construction adds no native primitive or forwarding port; inherited old
   operations come from generic structural transport. Publish the additive native
   tuple over the exact frozen base with no accommodation change to frozen base
   providers, old leaves, consumers, fixtures, kernel, contract source or codecs.
- **FR-008:** T008 independently verifies the final published formal, contract
   and native tuple against the exact tested B base plus the allowed post-B
   additions. Record exact immutable revisions, manifests and relevant
   executable/semantic identities. A relevant change to the tested mechanism,
   mathematical meaning, selection, invocation, retention, providers or
   consumers invalidates independence and requires corrected qualification, a
   fresh freeze and fresh independent choices/source fixation. Purely mechanical
   publication changes require verified identity preservation of the tested
   executable and semantic inputs.

## Scope of the skeleton

This feature names the complete **core witness domain** explicitly, including
the T001–T006 finite baseline witness and its T007–T008 post-B additive
qualification successors. It does not register or claim completion of any
broader existing category version.
All original obligations in the 88 category specs remain required and must
receive owner-local `tasks.md` decompositions at the following planning gate.
Those complete-version tasks wait for cas-dsl
T172, then follow the actual mathematical dependencies and milestone order.
Do not advertise Sets@1 or PointedSets@0 complete merely because the witness
has their primitive constructors. Publish the exact checked computational
restriction supplied by the formal owner, using existing domain/version
machinery without inventing a second mathematical category.

The native implementer receives accepted mathematical interfaces, the public
contract and native documentation. Independent answer expectations and the
acceptance implementation stay with cas-dsl. Review may inspect both after
implementation; provider code must never be written from protected fixtures.
Cas-dsl T161 must fix the independent literal C01–C09/C13–C14 source before
the affected native implementation begins. That source's existence and fixed
revision are a prerequisite, not an input granted to the leaf implementer.


## Success Criteria

- **SC-001:** The independent consumer satisfies every mandatory case in the
  [core transport contract](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/contracts/functorial-transport.md) using
  actual public calls, including object/map composition and continued map use.
- **SC-002:** For the fixed second representation and the fixed C11/C12
  derived-operation/source extensions, the unchanged public mechanism works
  without new transport machinery, saved construction data, a derived-operation
  primitive port or edits accommodating the trial. For post-B C16/C17, C16 adds
  no native primitive and C17 adds only genuine new-source primitive obligations
  through generic structural transport; the additive native tuple retains the
  exact frozen base and old consumers.
- **SC-003:** The compatible published tuple, including the final additive
  post-B tuple when T008 completes, is pinned and verified by cas-dsl T172; no
  full downstream category version is claimed complete from this witness.
- **SC-004:** T008 verifies that the final published formal/contract/native
  tuple retains the exact tested base B plus only the allowed post-B additions;
  any relevant base or mechanism change invalidates independence and requires a
  fresh freeze and fresh independent C16/C17 choices/source fixation.

## Assumptions

The selected finite witness and second representation are bounded choices for
demonstrating the user's general mechanism, justified in [research.md](research.md).
The mathematical owner must complete the actual definitions and laws, and the
native/contract owners must implement their interfaces. This specification
does not assume their completion or treat generated declarations as evidence
of native correctness. Existing full-version requirements are preserved.

## Development feedback dependency

The sole [feedback specification](../000-feedback-loop/spec.md) governs the
actual first runs, their existing bounds and their shared durable history.
Consume QC feature000 T009's complete selected-core recorder/publication tuple
before executing core feedback; no ignored parent timer or later all-profile
task substitutes for that capability. The separate mathematical acceptance
still belongs to cas-dsl. Full-profile followthrough uses the same owner and
does not add a product-runtime threshold or a second recorder.
