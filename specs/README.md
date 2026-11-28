# Category implementation specifications

Each directory owns one category's versioned computational specification and research. A version states supported concrete port domains; mathematical dependencies can co-develop and the category graph is not a serial schedule. Mathematical declarations are maintained in lean-categories; the released public interface comes from lean-cas-dsl-leaf-contracts. The kernel owns independent source acceptance. Select the actual category directory when using Spec Kit.

## Mathematical API notation

Each category specification states **categorical signatures** with the
first required version of each operation and later extensions of its
supported domain. The category and every object, arrow and mathematical
value in a signature have the meaning of the actual selected
lean-categories declarations. These are mathematical interface
requirements, not implementation types or a second catalogue.

**Objects, arrows and points are different kinds of mathematical data.**
Write X ∈ Ob(C) for an object of the selected category C and
f : X ⟶_C Y for a morphism in C. For a named functor F : C ⥤ D, its
two actions have signatures X ↦ F(X) ∈ Ob(D) and
f ↦ F(f) : F(X) ⟶_D F(Y). The notation does not declare new data types
named Ob or Hom. Use the category's actual Lean object and hom types.

In Sets, X is an object (a Lean type); a value x of X is the point
x : 1 ⟶_Sets X, with 1 the selected singleton. The usual registered point
source is Fin 1; declarations using the terminal object PUnit keep that
actual source. Their comparison is
Foundation/Terminals.singletonComparison. For a structured object
A ∈ Ob(C), U(A) means its underlying set under the actual selected
declared carrier functor U : C ⥤ Sets, including all parameters and
comparisons. Write x ∈ U(A) as shorthand for a point of that set.
This is not a morphism from the terminal object of C. For example,
the points of a ring are not ring homomorphisms from the zero ring.

An element operation is a morphism of the declared domain object to the
declared codomain object. With m : X × Y ⟶_Sets Z and actual points
x : 1 ⟶ X, y : 1 ⟶ Y, its computed result is
m ∘ ⟨x,y⟩ : 1 ⟶ Z. Thus gcd : ℤ × ℤ ⟶_Sets ℤ returns a point of the
selected integer object; matrix rank returns a point of ℕ. A natural
index n ∈ ℕ is a mathematical parameter, not a host integer type.
For a parameterized family m_n : X ⟶ Y use the actual parameter n,
rather than conflate this with a registered morphism X × ℕ ⟶ Y.
The distinction is determined by the formal declaration.

By contrast, cardinality : Core(Sets) ⥤ Cardinals returns an object
of the discrete category on Cardinal, and its action on an isomorphism
returns the actual equality arrow in that category. Module rank has
the analogous categorical target; annihilator : Core(Mod_R) ⥤ Ideals(R)
returns an object of the discrete category on Ideal R. Neither is a
point of an invented numeric type or a generator-valued result.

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
| `cat.groups` | 0 | [spec](013-groups/spec.md) | [research](013-groups/research.md) |
| `cat.additive_magmas` | 0 | [spec](014-additive-magmas/spec.md) | [research](014-additive-magmas/research.md) |
| `cat.additive_semigroups` | 0 | [spec](015-additive-semigroups/spec.md) | [research](015-additive-semigroups/research.md) |
| `cat.additive_monoids` | 0 | [spec](016-additive-monoids/spec.md) | [research](016-additive-monoids/research.md) |
| `cat.additive_groups` | 0 | [spec](017-additive-groups/spec.md) | [research](017-additive-groups/research.md) |
| `cat.additive_commutative_monoids` | 0 | [spec](018-additive-commutative-monoids/spec.md) | [research](018-additive-commutative-monoids/research.md) |
| `cat.semirings` | 0 | [spec](019-semirings/spec.md) | [research](019-semirings/research.md) |
| `cat.rings` | 0, 1, 2, 3 | [spec](020-rings/spec.md) | [research](020-rings/research.md) |
| `cat.commutative_monoids` | 0 | [spec](021-commutative-monoids/spec.md) | [research](021-commutative-monoids/research.md) |
| `cat.commutative_rings` | 0, 1, 2 | [spec](022-commutative-rings/spec.md) | [research](022-commutative-rings/research.md) |
| `cat.fields` | 0, 1, 2 | [spec](023-fields/spec.md) | [research](023-fields/research.md) |
| `cat.core_groups` | 0 | [spec](024-core-groups/spec.md) | [research](024-core-groups/research.md) |
| `cat.modules_r` | 0, 1 | [spec](025-modules-r/spec.md) | [research](025-modules-r/research.md) |
| `cat.modules_total` | 0 | [spec](026-modules-total/spec.md) | [research](026-modules-total/research.md) |
| `cat.arrows_modules_r` | 0, 1 | [spec](027-arrows-modules-r/spec.md) | [research](027-arrows-modules-r/research.md) |
| `cat.subobjects_modules_r` | 0, 1 | [spec](028-subobjects-modules-r/spec.md) | [research](028-subobjects-modules-r/research.md) |
| `cat.core_subobjects_modules_r` | 0, 1 | [spec](029-core-subobjects-modules-r/spec.md) | [research](029-core-subobjects-modules-r/research.md) |
| `cat.core_modules_r` | 0, 1 | [spec](030-core-modules-r/spec.md) | [research](030-core-modules-r/research.md) |
| `cat.bil_wform` | 0, 1 | [spec](031-bil-wform/spec.md) | [research](031-bil-wform/research.md) |
| `cat.bilin_module` | 0, 1 | [spec](032-bilin-module/spec.md) | [research](032-bilin-module/research.md) |
| `cat.arrows_bilin_module` | 0, 1 | [spec](033-arrows-bilin-module/spec.md) | [research](033-arrows-bilin-module/research.md) |
| `cat.integral_lattice` | 0, 1 | [spec](034-integral-lattice/spec.md) | [research](034-integral-lattice/research.md) |
| `cat.algebras` | 0 | [spec](035-algebras/spec.md) | [research](035-algebras/research.md) |
| `cat.schemes` | 0 | [spec](036-schemes/spec.md) | [research](036-schemes/research.md) |
| `cat.schemes_over_ring` | 0 | [spec](037-schemes-over-ring/spec.md) | [research](037-schemes-over-ring/research.md) |
| `cat.hausdorff_topological_commutative_monoids` | 0 | [spec](038-hausdorff-topological-commutative-monoids/spec.md) | [research](038-hausdorff-topological-commutative-monoids/research.md) |
| `cat.arrows_groups` | 0 | [spec](039-arrows-groups/spec.md) | [research](039-arrows-groups/research.md) |
| `cat.subobjects_groups` | 0 | [spec](040-subobjects-groups/spec.md) | [research](040-subobjects-groups/research.md) |
| `cat.arrows_sets` | 0 | [spec](041-arrows-sets/spec.md) | [research](041-arrows-sets/research.md) |
| `cat.core_subobjects_sets` | 0, 1 | [spec](042-core-subobjects-sets/spec.md) | [research](042-core-subobjects-sets/research.md) |
| `cat.subsets.point_predicates` | 0, 1 | [spec](043-subsets-point-predicates/spec.md) | [research](043-subsets-point-predicates/research.md) |
| `cat.subsets.subset_predicates` | 0, 1 | [spec](044-subsets-subset-predicates/spec.md) | [research](044-subsets-subset-predicates/research.md) |
| `cat.countable_sets` | 0 | [spec](045-countable-sets/spec.md) | [research](045-countable-sets/research.md) |
| `cat.enumerated_sets` | 0, 1 | [spec](046-enumerated-sets/spec.md) | [research](046-enumerated-sets/research.md) |
| `cat.ideals_r` | 0 | [spec](047-ideals-r/spec.md) | [research](047-ideals-r/research.md) |
| `cat.quotients_modules_r` | 0, 1 | [spec](048-quotients-modules-r/spec.md) | [research](048-quotients-modules-r/research.md) |
| `cat.module_points` | 0, 1 | [spec](049-module-points/spec.md) | [research](049-module-points/research.md) |
| `cat.subobjects_bilin_module` | 0, 1 | [spec](050-subobjects-bilin-module/spec.md) | [research](050-subobjects-bilin-module/research.md) |
