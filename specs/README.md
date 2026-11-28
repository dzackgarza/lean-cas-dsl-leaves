# Category implementation specifications

Each directory owns one category's versioned computational specification and research. A version states supported concrete port domains; mathematical dependencies can co-develop and the category graph is not a serial schedule. Mathematical declarations are maintained in lean-categories; the released public interface comes from lean-cas-dsl-leaf-contracts. The kernel owns independent source acceptance. Select the actual category directory when using Spec Kit.

## Mathematical API notation

Every category's spec has a version-tagged **Mathematical API**. Its rows
specify the actual mathematical functions, constructions, predicates and
functor actions that a realization must support, at the domains of the
corresponding versions. The local tag @n is the first required version of
that operation or domain extension. Versions are cumulative requirements;
an operation needed by a different category may be implemented earlier
without waiting for unrelated parts of the later version.

A signature names the selected mathematical parameters as well as operands.
U(C) denotes the actual selected carrier, Hom_C(X,Y) an actual morphism
set, and an arrow X→Y retains X and Y. The identity on X, composition of
composable arrows, point application when defined, and equality at the
declared admitted comparison domain use the same typed categorical
machinery in every category. A functor's object action F(X) and map action
F(f):F(X)→F(Y) use the actual selected functor, including dependent
parameters. A named comparison retains both maps when it is an
isomorphism. Products, kernels, quotients and lifts retain their actual
defining maps and any demanded mediators, not just object invariants.
Prop denotes a mathematical proposition: a computational decision is not
itself a formal proof.

These signatures are requirements on the accepted mathematical
declarations, not a separate language, wire schema or list of invented
operation IDs. The formal interface column names the existing declaration
or describes the exact missing declaration to establish upstream.
A formal-only construction uses its checked declaration. If an inherited
operation or declared computation derivation realizes the same selected
mathematical obligation, reuse it; a leaf need not register a redundant
port. The released contract generates exact typed computational addresses
from the accepted declarations and supported domains. Native engine
methods are selected in each category's research document. Protocol
registration, decoding, dispatch, lifetime and rendering are shared
infrastructure, not mathematical APIs.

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
