# Category implementation specifications

`089-core-transport-witnesses` owns the finite mechanism demonstration; it is not a new mathematical category or a replacement for the complete category versions.

The [common constitution](https://github.com/dzackgarza/cas-dsl/blob/1fcf7ddb5dda276e05c6ffe6694240f06f4ae41a/.specify/memory/constitution.md) (v3.14.0 or its authoritative successor) governs this repository. There is no separate leaf constitution. Each directory owns one category's versioned computational specification and research. A version states supported concrete port domains; mathematical dependencies can co-develop and the category graph is not a serial schedule. Mathematical declarations are maintained in lean-categories; the released public interface comes from lean-cas-dsl-leaf-contracts. The kernel owns independent source acceptance. Select the actual category directory when using Spec Kit. [`000-feedback-loop`](000-feedback-loop/spec.md) is not a category: it specifies the repository's development feedback loop under the kernel constitution §VII and [cas-dsl#16](https://github.com/dzackgarza/cas-dsl/issues/16).

## Artifact ownership and mathematical authority

- The common constitution governs enduring principles across owners. This repository's AGENTS.md and CONTRIBUTING.md govern local procedure, never the mathematics or another owner's implementation. The category spec.md fixes the independently required mathematical construction, exact typed input/output and selected comparisons, hypotheses and the supported version domain, with its original source and formal declaration references. Do not specify a native algorithm in that normative API.
- The formal owner, lean-categories, owns FOUNDATIONS.md, mathematical definitions, laws, checked correspondences with the intended mathematics, and exact dependent declarations. In case of a mathematical discrepancy, settle the intended construction from the original mathematical sources and require correction at the existing linked formal value/action/law task before binding. A formal-library identifier is not justification for a different meaning. Record the corrected receiving requirements at the affected category and its existing task links; do not maintain a second declaration registry. Contract generation and any compatibility alias belong to lean-cas-dsl-leaf-contracts. The independently selected mathematical meaning of the DSL, source/expected results, generic evaluation and acceptance belong to cas-dsl.
- The category-local research.md compares native computations on those exact admitted domains, including the actual maps and dependent results; plan.md (where used) and tasks.md fix the selected implementation, interfaces, prerequisites, controls and publication. If a shared primitive belongs to a different category or repository, use its actual public result and receiving owner task; only research its realization at that owner. Move implementation decisions out of the mathematical spec, not mathematical requirements out of scope.
- The requirements/specification author may inspect the independently authored source demand. A separate native implementer receives only the accepted mathematical interface, native research and public conformance requirements, not the protected source answers or acceptance implementation. The separate formal, contract, and cas-dsl authors retain their own authorities. A separate reviewer checks source/spec/research/task alignment and actual proofs or counterexamples before publication; repeat existing Spec Kit analysis after mathematical or domain changes. Provider-local controls are public separating equations, not a replacement for the independent acceptance. Preserve all previous correct version/task/source requirements and the frozen acceptance rules; no result, proof or expected answer is changed merely to match implementation.

## Selecting a version

The first scheduled implementation is [089-core-transport-witnesses](089-core-transport-witnesses/spec.md)
with its [tasks](089-core-transport-witnesses/tasks.md). It proves the common
mechanism using a deliberately bounded native domain. Complete the core gate
[cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate) before implementing the full
category versions below. Each of the 88 category directories owns a tasks.md
decomposition of every version, with the separate receiving implementer,
mathematical dependencies, constructor/primitive task, arrow/continuation task
and complete-version publication task. The version's whole original API remains
binding. Skeleton execution never closes a full-version task.

The following broad construction order applies **after that core gate**.


Begin with the **ordinary categorical construction calculus** at the
elementary mathematical categories. It is a product requirement in its
own right, not functionality introduced only when an advanced research
example mentions it. At each category give the actual objects and
mapping objects, evaluation, identities and composition; the structural
functors and classifiers; universal constructions, defining maps and
mediators; subobjects, quotients and subquotients; and the chosen
realizations and comparisons on its admitted basic domains. Close
these interfaces under their actual mathematical dependencies.
Develop a broad graph of working ordinary domains, beginning with
finite sets and finite diagrams, then elementary algebra, modules and
their actions and scalar changes. Extend ordinary algebra to grading,
filtration, tensor/exterior/symmetric powers and complexes before
advanced geometry, indefinite lattice or specialized research
algorithms. The category and operation are mathematically general;
the early computational domain is concrete, not a claim of arbitrary
algorithmic coverage. Do not make every ordinary construction a
prerequisite for unrelated source questions. These are two sources of
demand, not one serial list of globally required categories.

Use the actual fixed acceptance and spike questions as independent
checks and as further demand. Later research consumers extend the
working foundation; they do not determine its first set of basic
constructions. A formal construction or an existing mathematical
composite does not imply a new provider port.

The [earlier category-scope analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md), [workload routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.md), [spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md) and [comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) are existing demand and implementation research. Re-read the actual current sources; the archived V1/V2 and route heuristic are not current category-version assignments. Local specs identify the concrete source workload and mutual dependencies for each operation and its first required domain. Local research must compare every credible alternative before selecting native calls: inspect its actual APIs, supported objects/maps, exactness, complete dependent outputs, continuation behavior, existing adapters and conversion costs against the same requirements. Consult the archived survey and upstream native sources, including Sage/passagemath, SymPy, GAP/CAP, Julia/Oscar/Catlab, Macaulay2/Singular, Sagebrush, Symox, Symplex and maintained research implementations wherever relevant to that domain. A candidate need not be relevant to every operation, but its exclusion or selection must follow from the actual required interface, not a default language or CAS preference. Resolve unanswered material comparisons before treating a backend decision as settled. Preserve the source-backed comparison, rationale, limitations and superseding decisions in the category's research.md; a passing example is not a mathematical API specification. The comparative analysis of a shared native computation lives with the category that demands it; dependent categories identify the actual objects and maps they reuse and link to that analysis. For example, the [module comparison](025-modules-r/research.md#comparative-selection-actual-maps-and-presentations) selects the existing Singular-backed Sage Extensions presentation maps rather than a second Oscar implementation for the same polynomial presentation domain, while the [commutative-ring research](022-commutative-rings/research.md#version-3) retains the existing Oscar-backed prime-localization map. These are different mathematical operations, not competing commitments to a universal CAS.

The old full B0 and broad parity scope and research-consumer issues #7–#9
remain required beyond the basic frontiers. Prioritize the ordinary
categorical foundation over their specialized backend investigations;
do not turn this priority into a new global implementation gate. Do not spend the initial specification work on e.g. a
Picard–Fuchs algorithm or an indefinite cusp enumeration when quotient
maps, tensor mediators or scalar change are still unspecified.

### Deriving an introduction version from required computations

The [original operation-level category scope](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md)
is the existing backward derivation of the original fixed and recovered
spike questions. Use its actual source statements and required maps as
the starting requirements, not the archived layer ordering. Start from
a mathematical assertion together with its preceding selected
definitions and subsequent uses of results. Identify the actual
mathematical operation, inputs, result category, required morphisms,
selected lifts and comparison data. Close those requirements under the
actual parameter, construction and map dependencies; reuse an existing
formal composite wherever it supplies the result. The first version
needed by that closure introduces the operation at the corresponding
concrete domain.

Basic common-CAS functionality is an independent concrete source of
requirements, in addition to spike recovery. The native construction
evidence below and the category-local actual source/API references
establish that additional domain. A category which does not occur in the
spike is not thereby a prerequisite for spike recovery. Its early
foundation work co-develops with the actual interfaces it consumes.
A mathematically possible operation without a required source computation,
native construction obligation or dependency of one of these is not a
reason to introduce a computational version. In particular, recovering
a determinant does not require gluing lattices, and recovering a
finite group action does not require classifying all arithmetic groups.

The archived ceiling questions distinguish valid mathematical operations
from limitations of the old evaluator. The existing later requirements
remain due, including FR-010 and FR-078; their readings and admitted
concrete computations are specified at the relevant category owner.
A historical refusal is not by itself a promise of arbitrary algorithms
on all domains. This keeps the actual spike recovery, basic native
interoperability and later parity/consumer scope distinct without
inventing a second mathematical API.

### Native categorical-construction evidence

Sage's actual construction surface is useful evidence of the ordinary
mathematical machinery to provide. The research programme preserves the
[17-class Sage 10.9 source census](https://github.com/dzackgarza/research/blob/main/writing/data/sage-source-audit-10.9/sagemath-10.9-functorial-constructions.csv)
and its source coordinates; the historical count is not a current
runtime or parity result. The following links locate the corresponding
basic mathematical operations in the category-local specifications.
They are not a bijection of Sage categories with Lean categories, or
an additional dispatch registry.

| Sage construction evidence | Actual mathematical interface and owner |
| --- | --- |
| CartesianProducts | Selected diagram limits, projections, pairing and map action: [Sets](001-sets/spec.md#version-1), [Groups](013-groups/spec.md#version-0), [Modules](025-modules-r/spec.md#version-0). |
| Homsets | Mapping objects and actual composition/evaluation; enrichment at its mathematical owner, e.g. [Sets](001-sets/spec.md#version-0), [Modules](025-modules-r/spec.md#version-0). |
| IsomorphicObjects | Core and isomorphism fibres with both actions: [Core(Sets)](002-core-sets/spec.md), [Core(Groups)](024-core-groups/spec.md), [Core(Mod_R)](030-core-modules-r/spec.md). |
| Subobjects | Actual mono arrows and their fixed-ambient fibres: [Sets](006-subobjects-sets/spec.md), [Groups](040-subobjects-groups/spec.md), [Modules](028-subobjects-modules-r/spec.md). |
| Quotients | Actual epi arrows, projections and descents: [Sets](073-quotients-sets/spec.md), [Modules](048-quotients-modules-r/spec.md), [Groups](013-groups/spec.md). |
| Subquotients | Selected span M ←(i)— L —(q)→ Q with mono i and epi q sharing source L, with actual commuting comparisons and mediators (not an epi out of M); [Sets](073-quotients-sets/spec.md), [Modules](048-quotients-modules-r/spec.md). |
| Realizations, WithRealizations | Chosen object and presentation/equivalence fibres, preserving forward and inverse maps: [Core(Sets)](002-core-sets/spec.md), [FreeCover](051-free-cover-indexed/spec.md), [BasedModule](053-based-module-indexed/spec.md), [Coord](055-coord-indexed/spec.md). Sage's names are presentation evidence; no universal mathematical category called Realizations is assumed. |
| Algebras | Free linearization on the actual structured source; [associative algebras](075-associative-unital-algebras/spec.md), [monoid/group bialgebras](076-bialgebras-and-hopf-algebras/spec.md). Distinct from the [commutative under-category](035-algebras/spec.md). |
| TensorProducts | Actual monoidal tensor and universal maps: [Modules](025-modules-r/spec.md), [Bimodules](077-bimodules/spec.md), [Graded](078-graded-modules/spec.md). |
| DualObjects | Actual contravariant dual on admitted domains and evaluation: [Modules](025-modules-r/spec.md). Do not read a source-level covariant label as a variance theorem. |
| Graded | [Graded objects](078-graded-modules/spec.md), degree evaluation and actual convolution tensor. |
| Filtered | [Filtered objects](079-filtered-modules/spec.md), inclusion diagram and associated graded quotient. |
| Super, SignedTensorProducts | [Parity grading and signed tensor](080-super-modules/spec.md). |
| Topological | [Selected topology and continuous maps](082-topological-spaces/spec.md). |
| Metric | [Selected metric and its morphism convention](083-metric-spaces/spec.md). |

The comparison of native implementations lives in each corresponding
research.md. Reuse the existing Sage-family and GAP computations, the
existing Sage Extensions selected finite-diagram, group-action, presentation
and graded/power operations, with the compared native CAP/Catlab diagram alternatives where required, and
their documented competitors. The remaining source-accounting programme
covers every observed Sage binding and exact host; the construction table
does not replace it. It is the foundation to work on now.

## Mathematical API notation

Each category specification states **categorical signatures** with the
first required version of each operation and later extensions of its
supported domain. The category and every object, arrow and mathematical
value in a signature have the meaning of the actual selected
lean-categories declarations. These are mathematical interface
requirements, not implementation types or a second catalogue.

**The ambient universe is higher-categorical.** Use
[lean-categories FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md),
and the [research foundations](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md).
An object X of C is a point h_X:*→C; a morphism f:X→Y is a
point h_f:*→Map_C(X,Y); the same construction applies recursively
to higher cells. In the intended (∞,2)-category of ∞-categories
the mapping object between categories is their functor category,
not its set of isomorphism classes. Classifier membership is
the chosen homotopy-fibre point. A functor's action is evaluation
on the selected point, map and applicable higher cells.

The tables use ordinary object/morphism notation for the
initial locally 0-truncated realizations. Sets are the
0-truncated spaces; a point x of the decoded set X is *→X.
The registered singleton Fin 1 and terminal PUnit have their
actual comparison. For a structured object A in C, U(A)
means the selected underlying set under its actual functor,
with all parameters and comparisons. Write x∈U(A) for the
point of that set; where the underlying-element functor is
corepresentable, use its actual generalized element
(e.g. R→M in Mod_R for an element of M). This does not mean a
map from the terminal object of every structured category.

The mathematical API is model-independent in the stated
higher framework. Homological constructions are intrinsic
to their stable/derived ∞-category. A chain complex,
resolution, ordinary category or discrete set is a selected
realization or classical restriction with its actual comparison,
not a different ontology. The formal owner establishes adequacy
for the operations, higher cells and continuations in scope;
ordinary arithmetic need not implement arbitrary higher
coherence calculations.

An operation is a morphism in the chosen ambient domain, or
a functor or classifier lift as specified by the formal owner.
For an element operation m:X×Y→Z in Sets, the result on points
x:1→X and y:1→Y is m∘⟨x,y⟩. The registered fixed arity and
mathematical parameters determine its domain. A finite
associative fold uses the actual coherent associative
(Ass/A-infinity) structure, a nullary fold the chosen unit,
and an unordered finite-family fold the actual commutative
coherence. In Sets the corresponding ordinary laws suffice;
binary product syntax does not by itself supply variadic
semantics. A finite family has a selected index object,
with tuples as the specialization Fin(n).

Cardinality:Core(Sets)→Cardinals is an invariant functor.
Module rank is likewise cardinal-valued on its formally declared
hypotheses; matrix rank and subobject rank are obtained from the actual
linear-map image or subobject domain followed by that same rank. On
vector spaces it agrees with cardinal dimension; on integral domains
use the proved fraction-field comparison. On finitely generated PID
modules it counts the free basis index, not the carrier. Dimension of
a residue fibre and local freeness are separate constructions. Use the
explicit comparison n↦card(Fin(n)) from discrete naturals to
finite cardinal objects, and its inverse only on finite
cardinals. Native integer outputs are representations,
not the mathematical distinction between those targets.

For commutative R, Ideals(R) is the inclusion poset of
ideals. Its core has the existing discrete ideal realization.
Annihilator is the actual ideal-valued invariant on the core
of modules, with this comparison. A finite generating family
a:S→U(R) gives the image of the free-module map R^(S)→R;
retain the actual inclusion and any demanded free cover.
A choice of generators or of a normalized principal generator
is a lift in the relevant classifier fibre, not an
identification of ideals with tuples or elements. Gcd on
integers is the normalized principal generator of this ideal.
See the [ideal interface](047-ideals-r/spec.md) and
[mathematical analysis](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/research.md#higher-categorical-semantics-and-intrinsic-invariants).

In the API tables, 𝒫(X) is the registered Sets object Set X,
𝒫_fin(X) is the registered Sets object Finset X, and
Y^X is the registered object of maps X → Y. Multiset(X) is the quotient
of finite lists of points of X by permutation (Lean Multiset X), not
a serialization format. Ω is the registered truth-value object Prop
in Sets. A predicate is a morphism P : X ⟶_Sets Ω; evaluation at x
gives P ∘ x : 1 ⟶ Ω. A computed decision of the proposition is not a
Lean proof or a proof-producing leaf. For nonconcrete categories the
actual mathematical equality or relation on their objects/arrows is
specified directly; the existing formal judgement and its computation
remain distinct.

A selected limit is its actual cone over the specified diagram;
a selected colimit is its actual cocone. A selected subobject is the actual
mono-arrow object in the corresponding full subcategory; a quotient
is the epi-arrow object. At a fixed ambient, selected monos form a thin
category; their isomorphism classes form the subobject poset. A selected
subquotient is the span M←L→Q of a mono into M and epi out of L.
For a map between spans with ambient map a:M→M′, middle map b:L→L′ and quotient map c:Q→Q′ require a∘i=i′∘b and c∘q=q′∘b. Over fixed M take a=id_M. Retain all endpoint objects
and actual mediators. Neither span leg is recovered from an invariant. An isomorphism retains its two actual
arrows and the formal inverse laws. A cartesian lift retains its
actual dependent object and all defining/comparison maps, with its
factorization map on the actual admitted domain. The API can demand
all the data of a mathematical construction, without turning its
laws into certificates to be supplied by an engine.

The formal interface column identifies the actual declaration family.
The exact dependent signature of an existing registered declaration
is authoritative, including implicit hypotheses, selected categories,
universes, and its object/map action. A required addition describes
the actual mathematical object or morphism to formalize and its
defining relation; it does not declare a locally invented formal
type, pretend a registry ID exists, or authorize a private wire
operation. Establish the actual upstream definition/registration
before generating the public contract. Purely formal constructions
use the checked mathematical path. Reuse declared derivations and
inherited actions; the table names mathematical requirements even
where one implementation serves several of them.

Native integers, strings, arrays, opaque handles and other host or
wire data are representations at the implementation boundary only.
For example an exact integer encoding denotes a point of the
selected ℤ, and a polynomial encoding denotes a point of the selected
R[x]; its coefficient map is part of the selected mathematical data.
The public typed contract must bind every encoding to that actual
object or morphism type. The category's research document identifies
native routines and conversions for those denotations. The common
binding supplies transport, registration, codecs, dispatch and
lifetime. None is a mathematical operation.

### Scope of a mathematical API

The versioned tables describe the intrinsic operations and their
dependent data demanded by the planned workloads. Include mapping
objects, evaluation, classifiers, universal mediators, invariants
and presentation fibres where those workloads or their mathematical
dependencies require them.
A chosen computational domain restricts a mathematical operation
without changing its codomain or laws. The table's introduction
version is binding for the full mathematical interface in that domain;
the version narrative specifies its concrete input presentations and
the supported refinements. In particular, a free construction on a
finite generator family does not require enumerating the generally
infinite free object, and a formal quotient construction need not
promise arbitrary word-problem or isomorphism decisions.

The domains of parameter objects and result categories are the actual
selected domains of their respective specifications. For example, the
same finite linear-map construction extends from rationals to an
admitted polynomial coefficient ring with the corresponding module
and ideal interfaces. A dependency on the latter does not relocate
the linear-map operation. Compose the declared maps, comparisons and
universal properties rather than registering redundant ports for
every combination. When a new output requires a distinct category
interface, specify that interface at its mathematical owner using
the actual category, not an untyped value. The seven module property
and presentation specifications below make this distinction explicit:
FreeCover, BasedModule and Coord are different categories, even when
a provider uses the same native matrix routines.

| Category | Versions | Specification | Engine research |
| --- | --- | --- | --- |
| `cat.sets` | 0, 1, 2, 3, 4, 5, 6 | [spec](001-sets/spec.md) | [research](001-sets/research.md) |
| `cat.core_sets` | 0, 1, 2 | [spec](002-core-sets/spec.md) | [research](002-core-sets/research.md) |
| `cat.cardinals` | 0, 1 | [spec](003-cardinals/spec.md) | [research](003-cardinals/research.md) |
| `cat.cardinalities` | 0 | [spec](004-cardinalities/spec.md) | [research](004-cardinalities/research.md) |
| `cat.finite_sets` | 0, 1 | [spec](005-finite-sets/spec.md) | [research](005-finite-sets/research.md) |
| `cat.subobjects_sets` | 0, 1, 2 | [spec](006-subobjects-sets/spec.md) | [research](006-subobjects-sets/research.md) |
| `cat.boolean_algebras` | 0, 1 | [spec](007-boolean-algebras/spec.md) | [research](007-boolean-algebras/research.md) |
| `cat.partial_orders` | 0, 1 | [spec](008-partial-orders/spec.md) | [research](008-partial-orders/research.md) |
| `cat.linear_orders` | 0, 1 | [spec](009-linear-orders/spec.md) | [research](009-linear-orders/research.md) |
| `cat.magmas` | 0 | [spec](010-magmas/spec.md) | [research](010-magmas/research.md) |
| `cat.semigroups` | 0 | [spec](011-semigroups/spec.md) | [research](011-semigroups/research.md) |
| `cat.monoids` | 0 | [spec](012-monoids/spec.md) | [research](012-monoids/research.md) |
| `cat.groups` | 0, 1 | [spec](013-groups/spec.md) | [research](013-groups/research.md) |
| `cat.additive_magmas` | 0 | [spec](014-additive-magmas/spec.md) | [research](014-additive-magmas/research.md) |
| `cat.additive_semigroups` | 0 | [spec](015-additive-semigroups/spec.md) | [research](015-additive-semigroups/research.md) |
| `cat.additive_monoids` | 0 | [spec](016-additive-monoids/spec.md) | [research](016-additive-monoids/research.md) |
| `cat.additive_groups` | 0 | [spec](017-additive-groups/spec.md) | [research](017-additive-groups/research.md) |
| `cat.additive_commutative_monoids` | 0 | [spec](018-additive-commutative-monoids/spec.md) | [research](018-additive-commutative-monoids/research.md) |
| `cat.semirings` | 0 | [spec](019-semirings/spec.md) | [research](019-semirings/research.md) |
| `cat.rings` | 0, 1, 2, 3 | [spec](020-rings/spec.md) | [research](020-rings/research.md) |
| `cat.commutative_monoids` | 0 | [spec](021-commutative-monoids/spec.md) | [research](021-commutative-monoids/research.md) |
| `cat.commutative_rings` | 0, 1, 2, 3 | [spec](022-commutative-rings/spec.md) | [research](022-commutative-rings/research.md) |
| `cat.fields` | 0, 1, 2 | [spec](023-fields/spec.md) | [research](023-fields/research.md) |
| `cat.core_groups` | 0, 1 | [spec](024-core-groups/spec.md) | [research](024-core-groups/research.md) |
| `cat.modules_r` | 0, 1, 2 | [spec](025-modules-r/spec.md) | [research](025-modules-r/research.md) |
| `cat.modules_total` | 0, 1 | [spec](026-modules-total/spec.md) | [research](026-modules-total/research.md) |
| `cat.arrows_modules_r` | 0, 1, 2 | [spec](027-arrows-modules-r/spec.md) | [research](027-arrows-modules-r/research.md) |
| `cat.subobjects_modules_r` | 0, 1, 2 | [spec](028-subobjects-modules-r/spec.md) | [research](028-subobjects-modules-r/research.md) |
| `cat.core_subobjects_modules_r` | 0, 1 | [spec](029-core-subobjects-modules-r/spec.md) | [research](029-core-subobjects-modules-r/research.md) |
| `cat.core_modules_r` | 0, 1, 2 | [spec](030-core-modules-r/spec.md) | [research](030-core-modules-r/research.md) |
| `cat.bil_wform` | 0, 1 | [spec](031-bil-wform/spec.md) | [research](031-bil-wform/research.md) |
| `cat.bilin_module` | 0, 1, 2 | [spec](032-bilin-module/spec.md) | [research](032-bilin-module/research.md) |
| `cat.arrows_bilin_module` | 0, 1, 2 | [spec](033-arrows-bilin-module/spec.md) | [research](033-arrows-bilin-module/research.md) |
| `cat.integral_lattice` | 0, 1, 2 | [spec](034-integral-lattice/spec.md) | [research](034-integral-lattice/research.md) |
| `cat.algebras` | 0, 1 | [spec](035-algebras/spec.md) | [research](035-algebras/research.md) |
| `cat.schemes` | 0, 1 | [spec](036-schemes/spec.md) | [research](036-schemes/research.md) |
| `cat.schemes_over_ring` | 0, 1 | [spec](037-schemes-over-ring/spec.md) | [research](037-schemes-over-ring/research.md) |
| `cat.hausdorff_topological_commutative_monoids` | 0 | [spec](038-hausdorff-topological-commutative-monoids/spec.md) | [research](038-hausdorff-topological-commutative-monoids/research.md) |
| `cat.arrows_groups` | 0, 1 | [spec](039-arrows-groups/spec.md) | [research](039-arrows-groups/research.md) |
| `cat.subobjects_groups` | 0, 1 | [spec](040-subobjects-groups/spec.md) | [research](040-subobjects-groups/research.md) |
| `cat.arrows_sets` | 0 | [spec](041-arrows-sets/spec.md) | [research](041-arrows-sets/research.md) |
| `cat.core_subobjects_sets` | 0, 1 | [spec](042-core-subobjects-sets/spec.md) | [research](042-core-subobjects-sets/research.md) |
| `cat.subsets.point_predicates` | 0, 1 | [spec](043-subsets-point-predicates/spec.md) | [research](043-subsets-point-predicates/research.md) |
| `cat.subsets.subset_predicates` | 0, 1 | [spec](044-subsets-subset-predicates/spec.md) | [research](044-subsets-subset-predicates/research.md) |
| `cat.countable_sets` | 0, 1 | [spec](045-countable-sets/spec.md) | [research](045-countable-sets/research.md) |
| `cat.enumerated_sets` | 0, 1 | [spec](046-enumerated-sets/spec.md) | [research](046-enumerated-sets/research.md) |
| `cat.ideals_r` | 0, 1 | [spec](047-ideals-r/spec.md) | [research](047-ideals-r/research.md) |
| `cat.quotients_modules_r` | 0, 1, 2 | [spec](048-quotients-modules-r/spec.md) | [research](048-quotients-modules-r/research.md) |
| `cat.module_points` | 0, 1 | [spec](049-module-points/spec.md) | [research](049-module-points/research.md) |
| `cat.subobjects_bilin_module` | 0, 1, 2 | [spec](050-subobjects-bilin-module/spec.md) | [research](050-subobjects-bilin-module/research.md) |
| `cat.free_cover_indexed` | 0, 1 | [spec](051-free-cover-indexed/spec.md) | [research](051-free-cover-indexed/research.md) |
| `cat.free_cover` | 0, 1 | [spec](052-free-cover/spec.md) | [research](052-free-cover/research.md) |
| `cat.based_module_indexed` | 0 | [spec](053-based-module-indexed/spec.md) | [research](053-based-module-indexed/research.md) |
| `cat.based_module` | 0 | [spec](054-based-module/spec.md) | [research](054-based-module/research.md) |
| `cat.coord_indexed` | 0 | [spec](055-coord-indexed/spec.md) | [research](055-coord-indexed/research.md) |
| `cat.coord` | 0 | [spec](056-coord/spec.md) | [research](056-coord/research.md) |
| `cat.freemodules` | 0 | [spec](057-free-modules/spec.md) | [research](057-free-modules/research.md) |
| `cat.finitelygeneratedmodules` | 0 | [spec](058-finitely-generated-modules/spec.md) | [research](058-finitely-generated-modules/research.md) |
| `cat.finiterankmodules` | 0 | [spec](059-finite-rank-modules/spec.md) | [research](059-finite-rank-modules/research.md) |
| `cat.slice_sets` | 0 | [spec](060-slice-sets/spec.md) | [research](060-slice-sets/research.md) |
| `cat.coslice_sets` | 0 | [spec](061-coslice-sets/spec.md) | [research](061-coslice-sets/research.md) |
| `cat.pointed_sets` | 0 | [spec](062-pointed-sets/spec.md) | [research](062-pointed-sets/research.md) |
| `cat.core_pointed_sets` | 0 | [spec](063-core-pointed-sets/spec.md) | [research](063-core-pointed-sets/research.md) |
| `cat.endofunctors_sets` | 0–1 | [spec](064-endofunctors-sets/spec.md) | [research](064-endofunctors-sets/research.md) |
| `cat.well_ordered_sets` | 0 | [spec](065-well-ordered-sets/spec.md) | [research](065-well-ordered-sets/research.md) |
| `cat.core_well_ordered_sets` | 0 | [spec](066-core-well-ordered-sets/spec.md) | [research](066-core-well-ordered-sets/research.md) |
| `cat.enumerated_monotone_sets` | 0 | [spec](067-enumerated-monotone-sets/spec.md) | [research](067-enumerated-monotone-sets/research.md) |
| `cat.ordinals` | 0 | [spec](068-ordinals/spec.md) | [research](068-ordinals/research.md) |
| `cat.magmaswithtwooperations` | 0 | [spec](069-magmas-with-two-operations/spec.md) | [research](069-magmas-with-two-operations/research.md) |
| `cat.division_rings` | 0 | [spec](070-division-rings/spec.md) | [research](070-division-rings/research.md) |
| `cat.modules_over_rings_ext` | 0 | [spec](071-modules-over-rings-ext/spec.md) | [research](071-modules-over-rings-ext/research.md) |
| `cat.torsion_free_modules` | 0 | [spec](072-torsion-free-modules/spec.md) | [research](072-torsion-free-modules/research.md) |

### Basic families requiring catalogue registration

These names are mathematical family expressions, not registry identifiers. The accepted formal definitions and registrations belong to lean-categories. Their ordinary domains are part of the foundational version sequence.

| Mathematical family | Versions | Specification | Research |
| --- | --- | --- | --- |
| `Quotients(Sets)` | 0 | [spec](073-quotients-sets/spec.md) | [research](073-quotients-sets/research.md) |
| `Fun(BG,Sets)` | 0 | [spec](074-group-actions-sets/spec.md) | [research](074-group-actions-sets/research.md) |
| `AlgAss(R)` | 0 | [spec](075-associative-unital-algebras/spec.md) | [research](075-associative-unital-algebras/research.md) |
| `Bialg(R)` | 0 | [spec](076-bialgebras-and-hopf-algebras/spec.md) | [research](076-bialgebras-and-hopf-algebras/research.md) |
| `Bimod(R,S)` | 0 | [spec](077-bimodules/spec.md) | [research](077-bimodules/research.md) |
| `Graded(Mod_R)` | 0 | [spec](078-graded-modules/spec.md) | [research](078-graded-modules/research.md) |
| `Filtered(Mod_R)` | 0 | [spec](079-filtered-modules/spec.md) | [research](079-filtered-modules/research.md) |
| `Super(Mod_R)` | 0 | [spec](080-super-modules/spec.md) | [research](080-super-modules/research.md) |
| `Ch(Mod_R)` | 0 | [spec](081-complexes-modules/spec.md) | [research](081-complexes-modules/research.md) |
| `Top` | 0 | [spec](082-topological-spaces/spec.md) | [research](082-topological-spaces/research.md) |
| `MetricSpaces` | 0 | [spec](083-metric-spaces/spec.md) | [research](083-metric-spaces/research.md) |
| `Fun(BG,Mod_R)` | 0 | [spec](084-group-modules/spec.md) | [research](084-group-modules/research.md) |

## Implementation task rules

These rules apply to every category tasks.md. A separate native implementer
owns the local tasks; separate mathematical and contract implementers own
external dependencies. Their exact task IDs and source revisions are required,
not only a request or a cas-dsl-side description. The formal owner matrix
states every version's constructor-input, arrow-action and law/release scope;
a checked earlier task does not establish a later, wider computational domain.

Consume the published core contract (feature 002 T006), then the existing
feature 001 T014/T015 exporter and binding for newly accepted signatures.
Where one of feature 001 T021's value forms is needed, complete that form and
its named mathematical prerequisite before releasing a port that uses it.
No category-specific codec, ancestry lookup, saved initializer, provenance
cache or transport packet fills an absent source API. Public selected objects,
points and maps are ordinary typed results. A wholly formal or derived
interface introduces no artificial provider; use its existing primitive path.

A later version retains each previously published port on its declared
admitted input domain and adds only the per-port domain extensions explicitly
required by that version. A newly admitted carrier does not automatically
enlarge every earlier port's domain. A functor F:C→D may call a public
operation only when that operation's declared preconditions hold for every
admitted input in C; otherwise its source must be restricted to the
corresponding declared subcategory. Retaining a finite-only port does not
make it guaranteed on a larger source, and a partial-method fallback cannot
establish whole-source transport.

Neighboring mathematical interfaces can co-develop compatible candidates;
finish their actually used prerequisites, not unrelated entire libraries.
Native construction, arrow action and publication are separate implementation
children of that complete obligation. Do not mark a full version complete
from a skeleton, one example, an invariant alone, or an inventory of gaps.
The cas-dsl consumer owns independent mathematical expectations and executes
the full version and its returned-map continuations; the native implementer
neither reads protected expectations nor imports their fixtures.

### Native algorithm and binding correctness

For every primitive assigned to this unit, identify the selected existing native routine and its exact supported mathematical input domain from the linked native research/source. State the public-to-native interpretation of each ordered argument, selected endpoint, object, scalar parent and returned map. Establish for every admitted input that the native operation under those interpretations equals the declared public operation, with the specified error/admission boundary. For map-valued outputs prove the application equation at an arbitrary admitted point and preserve both endpoints; for chosen constructions prove their leg/mediator equations and stated uniqueness from the selected algorithm. Cite the source's correctness argument where it applies, and justify the wrapper's actual conversions, orientation and admission separately. A formal API theorem, successful native import, finite collection of examples or native class label is insufficient. Finite enumeration arguments must prove all of the actual finite domain is visited; infinite/symbolic domains use the selected algorithm's actual hypotheses and exact representation. No scope is reduced to the tested sample, no second checker/framework is introduced, and derived public bodies do not acquire native forwarding ports.

The exact file/case grammar is `just test-file BACKEND_FILE TEST_FILE::EXACT_CASE`
through feature000's existing shared runner. Before that local adapter exists,
core089 uses the already published `ai-test-focus --runner pytest` route with
its explicit prepared interpreter, exact file/case and existing timeout.
Neither command installs, synchronizes, builds an engine or imports backend
code instead of making the real registered process call. Formal statements
remain upstream, and CAS's protected expected answers remain unavailable to
native implementers. Each complete native producer publishes before its
consumer pins it; the consumer does not block its own input release.

## Concrete owner task index

Each version requires three implementation children: native constructors/primitives,
arrow actions and public continuations, then complete-version publication.
The linked task files must contain the exact domains and parent/formal task IDs
before the planning contribution is published. All
full-version work waits for the core gate; feature 089 is the sole minimal
native witness exception. Feature 000 T001/T002/T004 supply its focused
invocation, staged/outgoing hooks and current-core CI; independent feedback
engineering is not delayed by the substantive mathematics gate.

| Category specification | Implementation tasks | Versions |
| --- | --- | --- |
| [Sets category implementation](001-sets/spec.md) | [tasks](001-sets/tasks.md) | @0, @1, @2, @3, @4, @5, @6 |
| [Core Sets category implementation](002-core-sets/spec.md) | [tasks](002-core-sets/tasks.md) | @0, @1, @2 |
| [Cardinals category implementation](003-cardinals/spec.md) | [tasks](003-cardinals/tasks.md) | @0, @1 |
| [Cardinalities category implementation](004-cardinalities/spec.md) | [tasks](004-cardinalities/tasks.md) | @0 |
| [Finite Sets category implementation](005-finite-sets/spec.md) | [tasks](005-finite-sets/tasks.md) | @0, @1 |
| [Subobjects Sets category implementation](006-subobjects-sets/spec.md) | [tasks](006-subobjects-sets/tasks.md) | @0, @1, @2 |
| [Boolean Algebras category implementation](007-boolean-algebras/spec.md) | [tasks](007-boolean-algebras/tasks.md) | @0, @1 |
| [Partial Orders category implementation](008-partial-orders/spec.md) | [tasks](008-partial-orders/tasks.md) | @0, @1 |
| [Linear Orders category implementation](009-linear-orders/spec.md) | [tasks](009-linear-orders/tasks.md) | @0, @1 |
| [Magmas category implementation](010-magmas/spec.md) | [tasks](010-magmas/tasks.md) | @0 |
| [Semigroups category implementation](011-semigroups/spec.md) | [tasks](011-semigroups/tasks.md) | @0 |
| [Monoids category implementation](012-monoids/spec.md) | [tasks](012-monoids/tasks.md) | @0 |
| [Groups category implementation](013-groups/spec.md) | [tasks](013-groups/tasks.md) | @0, @1 |
| [Additive Magmas category implementation](014-additive-magmas/spec.md) | [tasks](014-additive-magmas/tasks.md) | @0 |
| [Additive Semigroups category implementation](015-additive-semigroups/spec.md) | [tasks](015-additive-semigroups/tasks.md) | @0 |
| [Additive Monoids category implementation](016-additive-monoids/spec.md) | [tasks](016-additive-monoids/tasks.md) | @0 |
| [Additive Groups category implementation](017-additive-groups/spec.md) | [tasks](017-additive-groups/tasks.md) | @0 |
| [Additive Commutative Monoids category implementation](018-additive-commutative-monoids/spec.md) | [tasks](018-additive-commutative-monoids/tasks.md) | @0 |
| [Semirings category implementation](019-semirings/spec.md) | [tasks](019-semirings/tasks.md) | @0 |
| [Rings category implementation](020-rings/spec.md) | [tasks](020-rings/tasks.md) | @0, @1, @2, @3 |
| [Commutative Monoids category implementation](021-commutative-monoids/spec.md) | [tasks](021-commutative-monoids/tasks.md) | @0 |
| [Commutative Rings category implementation](022-commutative-rings/spec.md) | [tasks](022-commutative-rings/tasks.md) | @0, @1, @2, @3 |
| [Fields category implementation](023-fields/spec.md) | [tasks](023-fields/tasks.md) | @0, @1, @2 |
| [Core Groups category implementation](024-core-groups/spec.md) | [tasks](024-core-groups/tasks.md) | @0, @1 |
| [Modules R category implementation](025-modules-r/spec.md) | [tasks](025-modules-r/tasks.md) | @0, @1, @2 |
| [Modules Total category implementation](026-modules-total/spec.md) | [tasks](026-modules-total/tasks.md) | @0, @1 |
| [Arrows Modules R category implementation](027-arrows-modules-r/spec.md) | [tasks](027-arrows-modules-r/tasks.md) | @0, @1, @2 |
| [Subobjects Modules R category implementation](028-subobjects-modules-r/spec.md) | [tasks](028-subobjects-modules-r/tasks.md) | @0, @1, @2 |
| [Core Subobjects Modules R category implementation](029-core-subobjects-modules-r/spec.md) | [tasks](029-core-subobjects-modules-r/tasks.md) | @0, @1 |
| [Core Modules R category implementation](030-core-modules-r/spec.md) | [tasks](030-core-modules-r/tasks.md) | @0, @1, @2 |
| [Bil Wform category implementation](031-bil-wform/spec.md) | [tasks](031-bil-wform/tasks.md) | @0, @1 |
| [Bilin Module category implementation](032-bilin-module/spec.md) | [tasks](032-bilin-module/tasks.md) | @0, @1, @2 |
| [Arrows Bilin Module category implementation](033-arrows-bilin-module/spec.md) | [tasks](033-arrows-bilin-module/tasks.md) | @0, @1, @2 |
| [Integral Lattice category implementation](034-integral-lattice/spec.md) | [tasks](034-integral-lattice/tasks.md) | @0, @1, @2 |
| [Algebras category implementation](035-algebras/spec.md) | [tasks](035-algebras/tasks.md) | @0, @1 |
| [Schemes category implementation](036-schemes/spec.md) | [tasks](036-schemes/tasks.md) | @0, @1 |
| [Schemes Over Ring category implementation](037-schemes-over-ring/spec.md) | [tasks](037-schemes-over-ring/tasks.md) | @0, @1 |
| [Hausdorff Topological Commutative Monoids category implementation](038-hausdorff-topological-commutative-monoids/spec.md) | [tasks](038-hausdorff-topological-commutative-monoids/tasks.md) | @0 |
| [Arrows Groups category implementation](039-arrows-groups/spec.md) | [tasks](039-arrows-groups/tasks.md) | @0, @1 |
| [Subobjects Groups category implementation](040-subobjects-groups/spec.md) | [tasks](040-subobjects-groups/tasks.md) | @0, @1 |
| [Arrows of sets category interface](041-arrows-sets/spec.md) | [tasks](041-arrows-sets/tasks.md) | @0 |
| [Core of subobjects of sets category interface](042-core-subobjects-sets/spec.md) | [tasks](042-core-subobjects-sets/tasks.md) | @0, @1 |
| [Point predicates of subobjects category interface](043-subsets-point-predicates/spec.md) | [tasks](043-subsets-point-predicates/tasks.md) | @0, @1 |
| [Subset predicates of subobjects category interface](044-subsets-subset-predicates/spec.md) | [tasks](044-subsets-subset-predicates/tasks.md) | @0, @1 |
| [Countable sets category interface](045-countable-sets/spec.md) | [tasks](045-countable-sets/tasks.md) | @0, @1 |
| [Enumerated sets category interface](046-enumerated-sets/spec.md) | [tasks](046-enumerated-sets/tasks.md) | @0, @1 |
| [Ideals of a fixed commutative ring](047-ideals-r/spec.md) | [tasks](047-ideals-r/tasks.md) | @0, @1 |
| [Quotients of fixed-ring modules category interface](048-quotients-modules-r/spec.md) | [tasks](048-quotients-modules-r/tasks.md) | @0, @1, @2 |
| [Module points category interface](049-module-points/spec.md) | [tasks](049-module-points/tasks.md) | @0, @1 |
| [Subobjects of bilinear modules category interface](050-subobjects-bilin-module/spec.md) | [tasks](050-subobjects-bilin-module/tasks.md) | @0, @1, @2 |
| [Indexed free covers](051-free-cover-indexed/spec.md) | [tasks](051-free-cover-indexed/tasks.md) | @0, @1 |
| [Finite-rank free covers](052-free-cover/spec.md) | [tasks](052-free-cover/tasks.md) | @0, @1 |
| [Indexed based modules](053-based-module-indexed/spec.md) | [tasks](053-based-module-indexed/tasks.md) | @0 |
| [Finite-rank based modules](054-based-module/spec.md) | [tasks](054-based-module/tasks.md) | @0 |
| [Indexed coordinatized modules](055-coord-indexed/spec.md) | [tasks](055-coord-indexed/tasks.md) | @0 |
| [Finite-rank coordinatized modules](056-coord/spec.md) | [tasks](056-coord/tasks.md) | @0 |
| [Free-module property category](057-free-modules/spec.md) | [tasks](057-free-modules/tasks.md) | @0 |
| [Finitely generated module property category](058-finitely-generated-modules/spec.md) | [tasks](058-finitely-generated-modules/tasks.md) | @0 |
| [Finite free rank property category](059-finite-rank-modules/spec.md) | [tasks](059-finite-rank-modules/tasks.md) | @0 |
| [Slices of Sets](060-slice-sets/spec.md) | [tasks](060-slice-sets/tasks.md) | @0 |
| [Coslices of Sets](061-coslice-sets/spec.md) | [tasks](061-coslice-sets/tasks.md) | @0 |
| [Pointed sets](062-pointed-sets/spec.md) | [tasks](062-pointed-sets/tasks.md) | @0 |
| [Core of pointed sets](063-core-pointed-sets/spec.md) | [tasks](063-core-pointed-sets/tasks.md) | @0 |
| [Endofunctors of Sets](064-endofunctors-sets/spec.md) | [tasks](064-endofunctors-sets/tasks.md) | @0, @1 |
| [Well-ordered sets](065-well-ordered-sets/spec.md) | [tasks](065-well-ordered-sets/tasks.md) | @0 |
| [Core of well-ordered sets](066-core-well-ordered-sets/spec.md) | [tasks](066-core-well-ordered-sets/tasks.md) | @0 |
| [Enumerated sets with monotone maps](067-enumerated-monotone-sets/spec.md) | [tasks](067-enumerated-monotone-sets/tasks.md) | @0 |
| [Ordinals](068-ordinals/spec.md) | [tasks](068-ordinals/tasks.md) | @0 |
| [Magmas with two operations](069-magmas-with-two-operations/spec.md) | [tasks](069-magmas-with-two-operations/tasks.md) | @0 |
| [Division rings](070-division-rings/spec.md) | [tasks](070-division-rings/tasks.md) | @0 |
| [Extension-of-scalars total category](071-modules-over-rings-ext/spec.md) | [tasks](071-modules-over-rings-ext/tasks.md) | @0 |
| [Torsion-free modules](072-torsion-free-modules/spec.md) | [tasks](072-torsion-free-modules/tasks.md) | @0 |
| [Quotients of Sets](073-quotients-sets/spec.md) | [tasks](073-quotients-sets/tasks.md) | @0 |
| [Sets with a selected group action](074-group-actions-sets/spec.md) | [tasks](074-group-actions-sets/tasks.md) | @0 |
| [Associative unital algebras over a commutative ring](075-associative-unital-algebras/spec.md) | [tasks](075-associative-unital-algebras/tasks.md) | @0 |
| [Bialgebras over a commutative ring](076-bialgebras-and-hopf-algebras/spec.md) | [tasks](076-bialgebras-and-hopf-algebras/tasks.md) | @0 |
| [Bimodules and handed scalar actions](077-bimodules/spec.md) | [tasks](077-bimodules/tasks.md) | @0 |
| [Graded modules](078-graded-modules/spec.md) | [tasks](078-graded-modules/tasks.md) | @0 |
| [Filtered modules](079-filtered-modules/spec.md) | [tasks](079-filtered-modules/tasks.md) | @0 |
| [Super modules and signed tensor](080-super-modules/spec.md) | [tasks](080-super-modules/tasks.md) | @0 |
| [Chain complexes of modules](081-complexes-modules/spec.md) | [tasks](081-complexes-modules/tasks.md) | @0 |
| [Topological spaces](082-topological-spaces/spec.md) | [tasks](082-topological-spaces/tasks.md) | @0 |
| [Metric spaces](083-metric-spaces/spec.md) | [tasks](083-metric-spaces/tasks.md) | @0 |
| [Modules with group action](084-group-modules/spec.md) | [tasks](084-group-modules/tasks.md) | @0 |
| [Cyclic left modules](085-cyclic-modules/spec.md) | [tasks](085-cyclic-modules/tasks.md) | @0 |
| [Torsors for a selected group](086-torsors/spec.md) | [tasks](086-torsors/tasks.md) | @0 |
| [Sets with injective maps](087-mono-sets/spec.md) | [tasks](087-mono-sets/tasks.md) | @0 |
| [Abelian groups](088-abelian-groups/spec.md) | [tasks](088-abelian-groups/tasks.md) | @0 |
