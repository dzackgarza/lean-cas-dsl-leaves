# Category implementation specifications

Each directory owns one category's versioned computational specification and research. A version states supported concrete port domains; mathematical dependencies can co-develop and the category graph is not a serial schedule. Mathematical declarations are maintained in lean-categories; the released public interface comes from lean-cas-dsl-leaf-contracts. The kernel owns independent source acceptance. Select the actual category directory when using Spec Kit. [`000-feedback-loop`](000-feedback-loop/spec.md) is not a category: it specifies the repository's development feedback loop under the kernel constitution §VII and [cas-dsl#16](https://github.com/dzackgarza/cas-dsl/issues/16).

## Selecting a version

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
| Subquotients | Selected mono followed by selected epi, with the actual comparison/mediators; [Sets](073-quotients-sets/spec.md), [Modules](048-quotients-modules-r/spec.md). |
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
Module rank is likewise cardinal-valued; matrix rank and
span dimension are obtained from the actual linear-map image
or generated submodule followed by that same rank. Use the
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
a selected colimit is its actual cocone. A subobject is the actual
mono-arrow object in the corresponding full subcategory; a quotient
is the epi-arrow object. An isomorphism retains its two actual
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
