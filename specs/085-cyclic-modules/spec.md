# Cyclic left modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `CyclicModules(R)`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md). This is a required mathematical refinement, not a claim that a catalogue ID already exists.

## Workload and dependency closure

The original spike's `ℤ/4 in CyclicModules(ℤ)`, annihilator, cardinality and underlying-set comparison, including the actual scalar restriction from ℤ/4 to ℤ, must retain this reading ([original tests](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L514-L620)). It requires Modules@0, the selected ring quotient and reindexing, finite free covers, Ideals@0, and the already specified underlying-set and cardinality routes. The property refinement must not implement its own module or scalar arithmetic.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | CyclicModules(R) is the full property subcategory of Mod_R on M admitting an epimorphism R↠M from the regular left module. Equivalently, there exists m:1→U(M) such that Rm=M: the linear map r↦rm sends 1 to m, and is surjective exactly when Rm=M. Its morphisms are all actual R-linear maps, not only isomorphisms or maps preserving a chosen generator. Forget the property by the full inclusion. | Register the property classifier and inclusion using the existing module-property and FreeCover interfaces, with the actual equivalence of the regular module and the free module on one index. |
| @0 | For R=ℤ and n>0, the actual quotient q:ℤ→ℤ/n gives a cyclic module by restriction of scalars on the regular ℤ/n module; q as a linear map is surjective. Retain q and its chosen generator q(1) when requested. In particular Ann_ℤ(ℤ/n)=(n), since a kills every residue iff it kills q(1), iff a∈ker(q). | The actual restricted regular module and its chosen rank-one cover; the annihilator belongs to the already specified ideal category via Core(Mod_R). |
| @0 | A point of the rank-one cover fibre retains its actual augmentation and both the index and generator. For selected x∈M, q_x:R→M sends r to r·x. It is a cover exactly when x generates. If q_x is epi, a unique map f:M→N with f(x)=y exists exactly when ker(q_x)⊆ker(q_y), where q_y(r)=r·y. This is the module quotient factor, not a new cyclic-category port. Cyclicity alone does not choose a generator. The zero module is cyclic, and every quotient of a cyclic module is cyclic by composition of epis. | Existing FreeCover and quotient constructions, not an alternative presentation of modules. |

## Version 0

The named integer residue modules, including modulus 1, and the ordinary regular/free rank-one and zero modules over the admitted rings. Retain their actual carrier maps and cyclicity evidence. No algorithm for deciding cyclicity of arbitrary modules is asserted.

For the named residue modules (n≥1), x mod n generates exactly when gcd(x,n)=1, by Bézout; the source relation kernel is nℤ for such x. This includes x=0 in ℤ/1, with kernel ℤ. Evaluate the noncanonical generator and both noninvertible map compositions in [modules.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/spike/modules.cas). Reject the [nongenerator](https://github.com/dzackgarza/cas-dsl/blob/main/tests/spike/negative/non-generating-cyclic-point.cas) and [incompatible target relation](https://github.com/dzackgarza/cas-dsl/blob/main/tests/spike/negative/non-descending-cyclic-map.cas) separately. This uses the ordinary named residue map interface of Modules@0 and the selected rank-one cover; do not require arbitrary integral presentations at @1 or an independently implemented Hom operation in this property category.
