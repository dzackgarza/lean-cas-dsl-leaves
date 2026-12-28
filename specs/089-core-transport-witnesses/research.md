# Design research: minimal native transport witnesses

## Source authority and complete scope

The requested first milestone is executable public-API composition, including
target constructors, actual maps and continued computations. It precedes
substantive downstream mathematics. The source audit read all category specs
and research documents at leaves revision
`5251a1b91baed752d894f499bcb465bb3faec6cc`, the original cas-dsl task list and
category-version matrix, and the public contract. Each existing version keeps
its full source domain and mathematical API. This core witness does not mark a
full category version complete.

The complete category-local research remains authoritative for native selection.
The witness reuses [Sets](../001-sets/research.md),
[FiniteSets](../005-finite-sets/research.md) and
[PointedSets](../062-pointed-sets/research.md); downstream tasks cite their own
category's research and the exact receiving formal owner task.

## Native primitives selected from that research

| Required public computation | Existing native path and constraint |
| --- | --- |
| Finite objects and all total finite maps on admitted labels | Sage `Set`, `FiniteEnumeratedSet` and `FiniteSetMaps(A,B).from_dict`; preserve actual point values, endpoints, evaluation and composition. Native serialization strings do not define equality. |
| Singleton and coproduct | Existing finite singleton and tagged disjoint-union construction; return actual injections and copairing at the selected endpoints. No free-pointing-specific native solver. |
| Binary product | Existing native product parent, `cartesian_projection` and actual pairing. The Sets research records that raw unordered Set factors cannot simply be called as finite product point constructors. Reuse its working parent path rather than a wrapper or enumeration fallback. |
| Pointed objects and point-preserving maps | The selected coslice/marked-point interface already specified by PointedSets; expose the actual underlying object, selected point and map through public APIs. Do not infer the point from a carrier or constructor history. |
| Finite Core(Sets)/Cardinals regression | Actual public finite extent/count and selected finite isomorphisms with both inverse conditions, plus the formal finite-cardinal constructor/action. This retains the original first-call obligation without claiming full later versions. |

The chosen finite domain includes empty sets, singleton sets, arbitrary admitted
finite labels and total maps. Pointed objects have an actual selected point;
their admitted maps preserve it. Those are requirements for the formal owner's
definitions and the native binding, not proofs supplied by this design document.

## Decision: keep derived mathematics at its formal owner

The formal owner defines free pointing, forgetting, products and their laws.
The common kernel evaluates those compositions. The leaf exposes only the
independently declared primitives and obtains their arguments from the shared
public binding. A target constructor consumes the outputs of public source
operations with their actual dependent types. A newly returned native value
must support those same operations without retaining its DSL initialization.

The public sum S(X,Y), its injections and its copairing are selected by their
parameters. The map S.map(f,g) is the declared copairing of the two target
injections composed with f and g. F(f) obtains X/X' from f's public endpoints
and uses S.map(f,id_1); it does not extract sum injections from F(X). The
product P(X,Y), projections and pairing follow the same parameterized rule.
A pointed product starts from the public underlying objects and selected
points, not a supposed product-cone accessor on an arbitrary pointed carrier.
Repeated calls must preserve exact declared endpoints through the formal
owner's public comparisons, including for the second representation. No
initialization cache or equality of opaque handles establishes that comparison.

The initial parallel-route control uses the fixed public coslice K↓FinSet,
K={0,1}. An object exposes its actual q:K→X and carrier X; a morphism exposes
u:X→Y satisfying its declared triangle. Carrier and pointed routes use those
public projections and the two public points of K. Their complete agreement
and disagreement laws belong to formal T007/T008. This adds no native solver
or full Coslice(Sets) version: the same finite-map primitives supply the
values and maps, without a construction-history packet.

The existing `backends/sage_set_limits.py`, `backends/sage_backend.py`,
`backends/sage_fin_rev.py`, `backends/wire.py` and manifest are reuse points,
not authority to preserve obsolete descriptor evaluation. Sets research already
identifies old `carrier`/bare-`functorAction`, serialized equality and incomplete
cone paths that must be replaced at their owners. Do not preserve those paths
inside a resource handle. A shared-binding defect is implemented by the separate
contract worker, not by a second SDK in this repository.

## Independent representation: a complete second native path

The initial Sage implementation uses `Set` for extents and
`FiniteEnumeratedSet` where native product parents require it. These are parts
of one initial realization, not two independent implementations. The
[FiniteEnumeratedSet manual](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_enumerated_set.html)
records order-sensitive equality and repeated entries; neither enumeration
order nor a repeated-list representation establishes extensional set equality.
The Sets research's raw unordered-product restriction still applies.

The comparison below covers the **whole initial finite interface**: arbitrary
admitted labels, all total finite maps, the empty set and singleton, selected
binary sums/products with actual legs and universal maps, finite extent/count,
and the pointed/coslice constructors and underlying public projections. It
compares existing computation, not completed cas-dsl integration.

| Native realization | Complete witness coverage and required boundary work | Decision |
| --- | --- | --- |
| Existing Sage labelled finite-map and selected-parent path | `FiniteSetMaps` supports the actual labelled domain/codomain and evaluation; the existing set/diagram research identifies singleton, tagged sum and product parents with their maps. Use duplicate-free extents and actual selected endpoints. Pointed values use the declared singleton-arrow interface. | Retain as initial tasks T001–T003. A Set/FiniteEnumeratedSet rename is not a second implementation. |
| **GAP/CAP non-skeletal FinSets** | Labelled `FinSet` and `MapOfFinSets` provide objects, total graphs and composition. The actual implementation supplies initial/terminal objects, selected products/coproducts, given-apex projections/injections and their mediators. Its internal `FinSetNC` order must be compared by public maps rather than treated as extensional equality. The same singleton-arrow representation supplies pointed structure without a separate pointed arithmetic engine. | Select for independent T004. Reuse the existing GAP/libgap process and shared public binding; bind these CAP computations without calling the initial Sage set implementation. |
| **Catlab labelled FinSetC** | Current `FinSetHash`/`FinFunctionDict` supports labelled sets/maps, while `finsetcat/Limits.jl` and `Colimits.jl` construct actual product/sum cones and universal maps. It can realize the same singleton-arrow pointed interface. Its skeletal alternative instead requires actual label bijections to ordinal representatives. Both need the same public selected-endpoint comparisons. | Viable complete alternative, but it requires a Julia provider boundary where the current repository already has a GAP entrypoint. Do not install a third provider for this trial. |

The selected CAP source is
[FinSetsForCAP at 5b3b0471f41040cfdcce606bf7392aa6c5d197db](https://github.com/homalg-project/FinSetsForCAP/blob/5b3b0471f41040cfdcce606bf7392aa6c5d197db/gap/FinSets.gi).
The source registers identity/composition (560–578), terminal and product
operations (589–640), initial objects (651–664), and coproduct operations
(695–721). In particular, `ProjectionInFactorOfDirectProductWithGivenDirectProduct`
and `UniversalMorphismIntoDirectProductWithGivenDirectProduct` operate at the
supplied actual apex; the dual given-coproduct APIs do the same. These existing
operations, not new native free-pointing or product-action solvers, are the
implementation targets. The [labelled-set manual, chapter 3](https://homalg-project.github.io/FinSetsForCAP/doc/chap3_mj.html)
documents labelled graphs, malformed-map rejection, selected products and
coproduct injections/mediators. It also warns that internally produced
`FinSetNC` objects need not use the sorted order of an explicit `FinSet` call.

The Catlab comparison uses inspected source at
[d1ea121e76d39c323c60a8a8fa9da5fa813f2988](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/basic_sets/set_impls/FinSetHash.jl),
including [finite dictionary maps](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/basic_sets/fun_impls/FinFnDict.jl),
[finite limits](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/finsetcat/Limits.jl)
and [finite colimits](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/finsetcat/Colimits.jl).
The current labelled implementation is not excluded by an overview that only
describes the ordinal skeleton.

### Exact label and selected-construction obligations

T004 is assigned to a separate native author using the published interface,
without access to protected cas-dsl acceptance fixtures. Every admitted finite
label remains an actual typed point. At the shared binding boundary, convert
through public point operations and actual label-preserving bijections where
a native representation differs. Construct those arrows from the current
public finite extent and map APIs; do not save the DSL initializer or assign
mathematical identity from a JSON string, an address or a cardinality. The old
[gap_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/5251a1b91baed752d894f499bcb465bb3faec6cc/backends/gap_backend.py)
is a process/libgap reuse point, but its `json.dumps` inventory and descriptor
recovery are not a conforming mathematical transport implementation.

For a repeated or reordered finite realization, the public comparison and its
inverse must preserve every actual label and satisfy both inverse laws. For a
compared arrow f:X→Y, the source and target comparisons must also make its
square commute; separate objectwise bijections do not establish that property.
No private FinSetNC order is a public source API or a canonical enumeration
assumption on every finite set. For a
selected sum, require the comparison to commute with both injections; for a
selected product, with both projections. Pairing/copairing must use the same
chosen endpoints. For a pointed value, require preservation of the actual
singleton map, including two different marks on the same carrier. These are
formal T001–T008/T011 interface and law obligations, tested through real
returned-map invocation, not inferences from native object equality.

The CAP native object/map values and selected singleton arrow are actual
mathematical values exposed by the public APIs. Binding an intrinsic native
representation is permitted; retaining constructor inputs, an ancestral
payload, a recipe or a private conversion table for later functor execution
is not. The public pointed constructor consumes its current carrier and point;
its source-independent projections work for native-produced objects as well.
Pointed-map admission uses the actual point-preservation triangle. CAP does
not need a newly invented pointed-set solver or a full coslice implementation.

Package preparation uses the existing `engine_python.py`/`CAS_GAP_PYTHON`
path and libgap boundary. The pinned
[package metadata](https://github.com/homalg-project/FinSetsForCAP/blob/5b3b0471f41040cfdcce606bf7392aa6c5d197db/PackageInfo.g)
names GAP, CAP, MonoidalCategories, CartesianCategories and Toposes dependencies.
T004 must prepare compatible published versions outside focused/hook checks,
record the tested versions and complete the whole initial finite domain. This
planning decision does not claim that those packages are already present or
that the required public boundary has been implemented. An environment failure
must be repaired there; it does not license narrowing the admitted domain or
substituting the initial Sage implementation under a new manifest name.

### Freeze and extension trials

The first baseline exposes only native tasks T001–T003 and contract tasks
T001–T003, with formal feature 010 T011's initial release. Cas-dsl T168 freezes
the actual core, contract and existing leaf revision. T004's CAP implementation
is then tested through that unchanged public consumer. Isolated independent
author preparation may occur before the freeze, but its implementation and
new declarations stay outside the initial pin and baseline consumer.

The formal diagonal and Arrow(FinPointed) extension trials likewise run against
the frozen kernel and old leaf revision. Their new mathematical definitions
and checked bodies belong to the formal owner. The initial closure includes
already generic arrow-domain and square-component public APIs, or checked
bodies grounded in its initial primitives; the later FinPointed instance must
not introduce a new native accessor. No leaf authors a private derivation or
forwarding method. The common consumer interprets the checked Lean bodies and
only genuine primitive calls cross the contract boundary.

### Post-B additive qualification and final-tuple verification

Contract002 T008 adds the actual mixed-engine C10 typed conformance on the
candidate providers before contract002 T006 publication and cas-dsl T182's
freeze of the final compatible base B. It uses the existing C10 Sage/CAP
continuation and public comparison equations in the contract specification; it
adds no leaf primitive and does not make the kernel an engine translator. The
base release identity therefore includes formal010 T012's fixed baseline,
completed contract002 T008 mixed-engine conformance incorporated in the
published T006 base and the published leaves089 T006 tuple.

After B is frozen, independent authorities choose C16's new derived construction
on old eligible objects and C17's new source category. Cas-dsl T183 fixes the
protected literal sources and expected relations; those protected contents,
fixtures and answers are not supplied to the leaf implementer. [Formal 010 v1.18c T017](https://github.com/dzackgarza/lean-categories/blob/9dbbc92e7302c15eae3bd35d833472fe97723c3f/specs/010-public-api-functorial-transport/records/v1.18.md#L83-L235)
publishes both constructions after T023, T016 and T606. The
[consumer T357](https://github.com/dzackgarza/cas-dsl/blob/618af73de11c818457d2d49fb503768ff6b8e537/specs/001-categorical-research-language/records/v1.18.md#L51-L83)
pins that immutable publication before T183.
[Contract 002 T033](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c127d37227c1b682f19eb3444193720220aac68d/specs/002-core-functorial-transport/records/v1.18.md#L77-L112)
requires both T017 and T183 before contract T009 publishes its projection.
Thus the existing prerequisite of leaf T031, dzackgarza/lean-cas-dsl-leaf-contracts#16:T009,
already orders both providers before T007. Compare the published T017 revision
in both pins. Stop if it is missing or differs. These links identify tasks.
Their planning revisions cannot substitute for a publication after the freeze.

T007 follows T006 and T183/T182 and those public post-B publications. It
implements only genuine primitive obligations of the independently chosen new
source C17, using existing native routines through the unchanged shared binding.
C16's derived construction adds no new native primitive, no forwarding port and
no old-object edit; C17 obtains inherited old operations through generic
structural transport. The additive native tuple must retain the exact frozen B
providers, kernel, contract source/codecs, old consumers and fixtures unchanged,
with only the new-source primitive additions and additive manifest entries. Any
frozen-base or contract accommodation invalidates B and both trials.

After cas-dsl T184 executes both C16/C17 trials through the real runtime and
public session, T008 independently verifies the final published
formal/contract/native tuple. It checks the exact tested base B identities and
the permitted additive formal publication, contract002 T009 projection and
leaves T007 native tuple, and confirms C16 used no new primitive and both trials
kept their public maps and continuations. A relevant change to kernel, binding,
old leaves/providers, consumers, mathematical meaning, selection, invocation,
retention or tested inputs invalidates independence and requires corrected
qualification, a fresh B freeze and fresh independent choices/source fixation.
Purely mechanical publication changes need independently verified identity of
the tested executable and semantic inputs. Previously disclosed fixed controls
remain mandatory regressions but cannot re-establish fresh choice. T008 leaves
the protected questions, expected relations and old fixtures untouched.

## Alternatives and reasons

- Completing broad Sets/PointedSets versions first would delay the requested
  mechanism test with unrelated mathematics. The explicit witness restriction
  co-develops with the core, and all original complete versions remain required.
- A native port for every derived method would require the very forwarding edits
  the frozen trial is meant to exclude. Existing primitive composition is enough
  only after the formal owner supplies its checked derivation and the kernel runs it.
- An ancestry cache or saved initializer would fail independently created values.
  Public selected points and actual maps remain ordinary category operations.
- A second wrapper, map algebra or pointed-set arithmetic engine would duplicate
  the native routines already compared in the category-local research.
- Provider fixtures cannot establish independent mathematical correctness. The
  leaf receives public interfaces; cas-dsl owns protected expected answers.

## Owner handoffs and full downstream work

Every full category version receives native construction, arrow/continuation and
complete publication tasks. They consume the exact narrow formal task rather
than waiting for an entire unrelated formal feature. Sage Extensions repairs
needed by Top, group actions and module powers have their own task groups and
separate implementer; the leaf worker consumes their committed API.

The [consumer order](https://github.com/dzackgarza/cas-dsl/blob/618af73de11c818457d2d49fb503768ff6b8e537/specs/001-categorical-research-language/tasks.md#L1465-L1539)
supersedes the earlier condition in [issue 11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11)
that made the mathematics of the independent trial wait for T172. That
condition would make the trial depend on its own result. Complete category
versions follow version one. The finite witness alone closes no category.

Candidate native evidence precedes contract 002 T006. The published contract
allows 089 T030 to pin it and 089 T006 to publish the native baseline.
The consumer freezes B at T182, pins the subsequent formal additions at T357
and fixes the independent sources at T183. After 089 T031 pins the additions,
T007 supplies its new claims for the trial at cas-dsl T184. Only then can
089 T008 verify the published combination. T172 records the finished core
after T184, T008 and the current-core CI of feedback 000 T004. The focused
and commit checks of feedback 000 T001 and T002 remain prerequisites of
their callers. T003 retains the shared timing obligation. A failing core
check requires a repair without changing the admitted domain, replacing
an expected answer or accepting an empty selection.

The final-core qualification successors T007/T008
cover the post-B additive tuple: T007 publishes only genuine new-source
primitives for the independently chosen C17 source and no primitive for C16;
T008 verifies the final published tuple retains the exact frozen base plus only
the allowed additions and applies the invalidation/fresh-choice rule. Native
handles manage resource lifetime only;
scope expiration cannot manufacture a new mathematical interpretation.
