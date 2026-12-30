# Chain complexes of modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Ch(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

Elementary homological machinery follows ordinary module calculus. Co-develop the bounded finite grading, Modules@0–1 and their actual arrow, subobject and quotient interfaces. Degreewise finite-free scalar extension uses ModulesTotal@0; integral presented terms use Modules@1 and their @1 map/quotient domains. Neither needs geometric cohomology or the later polynomial-presentation algorithms.

**Concrete native-source demand.** [test_cochain_complexes.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_cochain_complexes.sage) and the independent [complexes-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/complexes-v0.cas): Selected cycles, boundaries, quotient and actual cycle-class maps in two different integral complexes.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Homological convention: objects have terms C_n and differentials d_n:C_n→C_{n−1} with d²=0; cohomological convention has d^n:C^n→C^{n+1}; the reindexing relation C^n=C_{-n} is an explicit reindexing functor/comparison changing degree convention, with shifts, differential signs, cone differentials, tensor/Hom gradings, augmentation and derived comparison specified as actual data, never inferred from a backend representation or silently interchanged. Maps are degreewise commuting maps; chain homotopies are degree-one maps h with f−g=dh+hd. Compute actual identity, composition, direct sum and shift preserving the differential sign; retain the actual reindexing comparison where a cohomological object is used. | Mathlib ChainComplex/CochainComplex; LeanCategories/Modules/ChainComplexModel.lean; explicit homological/cohomological convention and reindexing comparison. |
| @0 | Compute cycles ker(d_n), boundaries im(d_{n+1}), inclusion of boundaries into cycles, actual quotient H_n, and induced maps by restriction and descent between the selected source and target homology constructions. Preserve the quotient equation, identities, composition and equality on homotopic maps. For composable A--f→B--g→C with gf=0, the selected image inclusion im(f)↪B factors through the selected kernel inclusion ker(g)↪B by the uniquely determined map over B; exactness at B means that actual comparison map is an isomorphism, retaining its endpoints, commuting equations and inverse. Equality of subobject classes/isomorphism classes is shorthand, not literal equality of chosen representative objects or morphisms, and is never replaced by equality of ranks or native objects. | Arrows/Quotients(Mod_R); actual homology functor and image-to-kernel comparison. |
| @0 | For commutative R and all complexes C,D of R-modules, the tensor complex has degree n the direct sum of C_i⊗_R D_j over all i+j=n and differential d⊗id+(−1)^i id⊗d on C_i⊗_R D_j. No boundedness, finiteness or freeness is a hypothesis; at version 0 the computation is required for bounded complexes of finite free modules, where the differentials are finite matrices. For the selected cochain map f:C→D, the mapping cone has terms D^n⊕C^{n+1}, signed differential (y,x)↦(d_D y+f^{n+1}x,−d_C x), actual inclusion D→Cone(f), projection Cone(f)→C[1], and retained degreewise biproduct maps. Its triangle is in the homotopy category, with the declared comparison into the derived category; retain the valid cochain cone construction in its actual domain and correct signed differential. | FOUNDATIONS stable enhancement and relative tensor; ChainComplexModel/StableEnhancement; explicit sign and indexing comparisons. |
| @0 | General resolutions are augmented complexes with the formal owner's distinctions (FOUNDATIONS §13.10, research foundations §76.2, Weibel §2.2, formal #62): selected augmented diagram, epimorphic augmentation, free cover, framing by a selected isomorphism, full resolution, truncation degree, amplitude, and termwise finite/free/projective conditions are independent classifiers. A chosen free resolution of M has free terms and augmentation inducing the required quasi-isomorphism/exactness to M in degree 0; terms may be unbounded and non-finite. Boundedness and finite-free terms are extra restrictions, not the definition. The dual-number example shows the restriction is false: for R=k[ε]/(ε²) and k=R/(ε), the infinite free resolution with all differentials multiplication by ε is exact in positive degrees (ker ε·=im ε·=(ε)), and after −⊗_R k all differentials vanish, so Tor_n^R(k,k)≅k for every n≥0; a bounded projective resolution would force Tor to vanish in sufficiently high degrees. Finite presentation/generation does not supply a bound. A requested finite range of Tor/Ext may be computed from enough terms of an adequate chosen resolution with the exact tensor/Hom hypotheses; do not require a globally bounded resolution for every finitely presented module. Preserve actual degrees, signs, differentials, augmentations, syzygies, comparison morphisms and derived adequacy; the original full #7/#9 workloads remain Modules@2. | FOUNDATIONS §13.10 and stable enhancement; formal #62; dual-number counterexample; explicit resolution/augmentation/truncation/amplitude/termwise hypotheses and finite-range derived comparison. |

## Version 0

Bounded complexes of finite free modules over ℤ and admitted exact fields, and bounded complexes of finitely presented ℤ-modules (including nonfree terms, not only their resolutions). Include the selected finite integral free resolutions and their actual augmentation maps. The general definition of a resolution is not narrowed to this bounded finite-free model; the omitted degrees in the finite presentation are zero, while general resolutions may have unbounded terms. Admit all differential and chain-map equations on the finite generators of the actual source terms. Admit a cycle by its kernel membership, not by a chosen representative of a quotient. Ordinary cochain comparison by index reversal retains degree and sign conventions.

On finite free terms, extend scalars degreewise along the admitted coefficient map, applying the actual extension functor to every differential and component map. Preserve the selected extended terms, differentials and comparison maps. Do not compute homology first and extend the resulting modules instead. Use a chosen adequate projective/flat/free resolution model with an actual comparison to the resolved object when claiming a derived extension; ordinary extension of an arbitrary nonfree complex has no such guarantee, and a finite requested range does not assert a bounded resolution exists.

The independent fixture exercises nonfree integral terms, distinct cochain maps and their induced quotient maps, composition, a supplied homotopy and non-flat degreewise extension. Reject a noncommuting component family, a nonzero differential composite, and a noncycle at mathematical admission. Reuse the native module restriction and quotient descent rather than a separate homology-map evaluator or a reconstruction of a new equal-looking quotient.

Co-develop the native signed cone and its actual component maps with the
finite-free and presented biproduct and arrow calculus of Modules@0–1.
The [cone/resolution control](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/complex-cones-v0.cas)
distinguishes the off-diagonal component from the signed shifted
differential, verifies the selected augmentation on an actual nonzero
class, and extends the chosen free model along ℤ→𝔽₂. Admit a free resolution on its general definition when all selected terms are free on the admitted domain and the augmentation/quasi-isomorphism induces the required homology isomorphisms to the resolved module in the declared degrees (with exactness in the augmented positive degrees); reject the identity on the nonfree degree-zero ℤ/2 complex and the zero augmentation of the free two-term doubling complex independently. The general definition does not demand a bounded finite-free presentation; do not admit a nonfree term as a free resolution merely because its underlying presentation is convenient. Acyclic
presented cones need not be contractible; do not use their acyclicity to
supply an ordinary chain equivalence, a contraction or an inverse map;
reject the proposed contraction of the exact augmentation cone in the
independent noncontractible-acyclic-complex.cas control.
The cone, shift and augmentation accessors use the retained actual
biproduct/complex constructions rather than separate computational ports.
