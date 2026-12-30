# Subobjects Groups category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.subobjects_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catsubobjects_groups) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed). Required closure: Kernel of sign/trivial/identity on S3 and actual alternating subgroup inclusion; [039-arrows-groups](../039-arrows-groups/spec.md)@0, [013-groups](../013-groups/spec.md)@0. Co-develop the finite set quotient and finite action interfaces ([074-group-actions-sets](../074-group-actions-sets/spec.md)@0); no lattice category is needed for finite cosets or double cosets.

**@1.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec), [coxeter.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/coxeter.sage). Required closure: Selected finite discriminant or supported matrix action → stabilizer/transporter → coset/orbit → subgroup inclusion and map; For the supplied finite discriminant group, pairing and action use the ordinary finite group operations and the actual discriminant interface of [034-integral-lattice](../034-integral-lattice/spec.md)@1; for arithmetic matrix group maps co-develop [013-groups](../013-groups/spec.md)@1 and [039-arrows-groups](../039-arrows-groups/spec.md)@1 with the required lattice @2 ports. Do not make completion of lattice @2 (which itself uses the subgroup locus and finite action) a prerequisite of those finite computations.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For G∈Ob(Groups) and H:Subgroup G, the mono-arrow (H↪G)∈Ob(Subobjects(Groups)). Alternating(n)=(Alt(Fin n)↪Sym(Fin n)), kernel(f)=(ker f↪G), center(G)=(Z(G)↪G) for f:G⟶H, are the actual subgroup objects. | obj.subgroups.subgroup, obj.subgroups.alternating, obj.subgroups.kernel, obj.subgroups.center; compute on supplied group/subgroup presentation. **Original source demand:** `obj.subgroups.alternating`: [groups.alternating.three_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L34). |
| @0 | For G∈Ob(Groups), X∈Ob(Sets), action homomorphism ρ:G⟶_Groups Sym(X) (the group Equiv.Perm X) and x:1⟶X, stabilizer is the subgroup object ({g∈G:ρ(g)(x)=x}↪G), with its actual ambient. | obj.subgroups.action_stabilizer. The supplied action and point are part of the mathematical input; no enumeration of unrelated group actions. |
| @0 | Domain:Subobjects(Groups)⥤Groups and Inclusion:Subobjects(Groups)⥤Arr(Groups), object and square actions on the selected subgroup. | fun.subobjects_groups.domain, fun.subobjects_groups.inclusion, meth.inclusion. **Original source demand:** `fun.subobjects_groups.domain`: [groups.alternating.three_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L34). |
| @0 | Decide the actual abelian/commutative/finiteness predicates via the selected group and set interfaces; card of the underlying domain is an object of Cardinals via the declared core functor. | prop.is_abelian, prop.is_commutative, prop.is_finite, meth.cardinality; no separate subgroup arithmetic. |
| @0 | For the selected subgroup, evaluate membership/equality in the actual ambient group and retain inclusion. Lift an admitted member to its unique point in the subgroup through that mono; no new mathematical operation beyond the selected point lift. For the B0 kernel examples use the actual kernel group and map, not merely its cardinality. | B0 groups.kernel.* and groups.alternating.three_card. |
| @0 | For fixed ambient G compute subgroup intersection, generated join, inclusion and equality, and map/comap along actual group homs. Given H↪G retain the left coset set G/H (classes gH) and right coset set H\G (classes Hg), as selected set quotients with projection and factor for invariant maps. Their index is their cardinal; quotient group structure requires normality. Left multiplication acts on G/H and right multiplication on H\G (use inversion to express the latter as a left action). On finite G compute normalizer, centralizer, normal closure and stabilizer of the actual subgroup-conjugation action. | Basic finite subgroup and action computations, not an arithmetic group classification; GAP subgroup and action API. |
| @0 | For selected H,K↪G with finite G, take the product group H×K and its left action (h,k)·g=i_H(h)g i_K(k)⁻¹ on U(G). The double-coset set H\G/K is its orbit quotient, with actual projection, factor, orbit fibre and stabilizer. Its projection factors through both H\G and G/K by their universal properties. A chosen representative family is a set section, not a group map or canonical choice. The stabilizer at g consists of pairs with i_H(h)=g i_K(k)g⁻¹; its projection to H identifies it with H∩gKg⁻¹ as a subgroup of G. | Reuse product, finite action, orbit and set quotient interfaces; no parallel double-coset evaluator or quotient group. |
| @1 | For the admitted research group map, take subgroup image and preimage with actual restriction and inclusion maps. Index is the cardinal of the coset set; quotient group requires normality. | Research #8 discriminant representation and stabilizers. |
| @1 | For the admitted finite discriminant or supported integral group action, compute the actual stabilizer, transporter and selected conjugate inclusion; preserve the chosen ambient group and map. | Research #8 cusp/stabilizer cases; original coxeter.sage and lattice_spec. |
| @1 | On the finite discriminant module enumerate the selected isotropic subgroup locus when requested, including actual subgroup inclusions and induced orbit representatives under the specified acting group. | Research #8 isotropic subgroup gluing and cusp comparison. |
| @1 | Extend these same selected coset and double-coset interfaces to supported research group presentations and actions; require the actual orbit/fibre and map hypotheses of each admitted reduction. | Research #8; no finite enumeration assumption for arithmetic groups. |

## Version 0

**Formal interface required:** Groups and Arrows(Groups); the registered subobject category in `Algebra/Subgroups.lean`, actual subgroup inclusion and ambient group, `fun.subobjects_groups.domain` and `fun.subobjects_groups.inclusion`. Implement the required existing subgroup computations, including cardinality, finiteness, abelianness and commutativity at the selected forms, using the supplied subgroup and inclusion. Execute the independent [finite coset continuation](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-cosets-v0.cas): distinct left/right projections for a nonnormal subgroup, two double-coset classes of different sizes, the actual descents and nontrivial stabilizer; reject a group quotient by the nonnormal subgroup and a noninvariant factor. The finite version is independent of @1 lattice consumers.

## Version 1

The #8 selected subgroup operations and action data for finite discriminant groups and the admitted integral matrix groups. The isotropic subgroup locus, actual orbit/stabilizer and selected coset comparisons arise from the stated gluing/cusp sources. No Sylow or composition-series census is an initial requirement.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
