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

The fixed C11/C12 examples were known before the T168 freeze. They test
unchanged implementation, not the independent *choice* of a new
construction. After the actual release candidate is frozen following
T170/T179/T171 and T006, use the existing formal/public contract/native
owner sequence for two independently chosen additional finite extensions.
No concrete extension, code, protected input or expected answer is selected
for the baseline authors before freeze. A new derived operation has no
new primitive; a new source with a structural functor may need only its
genuinely new primitive interface. Reuse the finite native operations
already researched here when they realize that interface; any further
required native choice is researched against the actual newly chosen
mathematical domain at T007, not guessed now. Separate additions must not
change the old executable, public interface or semantics. T008 compares
the exact tested and published tuple with existing release-identity
evidence, and requires a new independent choice against any materially
changed frozen baseline. The later broad independent extension experiment
is not replaced.

For mixed-engine execution the public label bijection and inverse are
actual mathematical arrows. For a Sage-produced f:X→Y and a CAP realization
of X′,Y′, use a_Y∘f∘a_X⁻¹ as the typed transferred map through ordinary
public comparisons; the equation a_Y∘f=f′∘a_X is the independent comparison
condition, not a private native conversion. Invoke the returned point or
map subsequently at its actual target/source. Products, coproducts and
marks use their defining public legs; selected objects that are isomorphic
are not interchangeable without those maps. The protected mixed-engine
workload remains owned by cas-dsl.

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

The original feedback-loop specification remains the owner of focused invocation,
hook input scope and CI/timing. Focused invocation, staged/outgoing hook
checks and current-core CI are required with the first real native slice and
before core closure. They are planned as T001/T002/T004 in that existing
feature. Independent feedback engineering proceeds alongside the core under
its actual producer dependencies; substantive mathematics alone waits for
T172. T003 preserves the complete shared timing/CI obligation and reuses the
current-core CI without making unrelated global timing history a core blocker.
Core failures are repaired without changing the admitted domain, replacing an
expected answer, or accepting an empty selector.

Candidate native evidence is supplied before the contract release. Contract
T006 publishes first, native T006 publishes against it, and cas-dsl T172 checks
the complete compatible tuple. Native handles manage resource lifetime only;
scope expiration cannot manufacture a new mathematical interpretation.
