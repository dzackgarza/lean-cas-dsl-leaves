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

## Independent representation trial

The first baseline uses only native tasks T001–T003 and contract tasks T001–T003,
with formal feature 010 T011's initial release. Cas-dsl T168 freezes the actual
core, contract and existing leaf revision. A separate native author then supplies
T004's second real representation or independent implementation using only the
public interface. The compared native Set and FiniteEnumeratedSet paths provide
existing candidates; the selected implementation must meet the same checked
finite domain and return arbitrary values. A manifest rename is insufficient.

The formal diagonal and Arrow(FinPointed) extension run after that freeze. They
must work with the original primitive bindings unchanged. This checks operation
extension and source-category extension separately from native representation
independence. Their new mathematical declarations and laws belong to the
formal owner; no leaf authors a private derivation or forwarding method.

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
hook input scope and CI/timing. Its focused native check supports the core;
broader hook/CI work follows T172. Core failures are repaired without changing
the admitted domain, replacing an expected answer, or accepting an empty selector.

Candidate native evidence is supplied before the contract release. Contract
T006 publishes first, native T006 publishes against it, and cas-dsl T172 checks
the complete compatible tuple. Native handles manage resource lifetime only;
scope expiration cannot manufacture a new mathematical interpretation.
