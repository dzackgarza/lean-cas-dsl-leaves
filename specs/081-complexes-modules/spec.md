# Chain complexes of modules

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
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
| @0 | Objects have terms C_n and differential d_n:C_n→C_{n−1} with d²=0. Maps are degreewise commuting maps; chain homotopies are degree-one maps h with f−g=dh+hd. Compute actual identity, composition, direct sum and shift, preserving the differential sign. | Mathlib ChainComplex/CochainComplex; LeanCategories/Modules/ChainComplexModel.lean. |
| @0 | Compute cycles ker(d_n), boundaries im(d_{n+1}), inclusion of boundaries into cycles, actual quotient H_n, and induced maps by restriction and descent between the selected source and target homology constructions. Preserve the quotient equation, identities, composition, and equality on homotopic maps. Exactness is equality of these subobjects. | Arrows/Quotients(Mod_R); actual homology functor. |
| @0 | Bounded finite free tensor complex has degree n the direct sum over i+j=n and differential d⊗id+(-1)^i id⊗d on degree i. For the selected cochain map f:C→D, the mapping cone has terms D^n⊕C^(n+1), signed differential (y,x)↦(d_D y+f^(n+1)x,−d_C x), actual inclusion D→Cone(f), projection Cone(f)→C[1], and retained degreewise biproduct maps. Its triangle is in the homotopy category, with the declared comparison into the derived category. A chosen free resolution is an actual augmented bounded nonpositive complex with selected finite free terms and quasi-isomorphic augmentation to the degree-zero object. Derive Tor/Ext using adequate chosen resolutions, tensor/Hom and homology; the original full #7/#9 workloads remain Modules@2. | FOUNDATIONS stable enhancement and relative tensor; ChainComplexModel/StableEnhancement; explicit sign and indexing comparisons. |

## Version 0

Bounded complexes of finite free modules over ℤ and admitted exact fields, and bounded complexes of finitely presented ℤ-modules (including nonfree terms, not only their resolutions). Include the selected finite integral free resolutions and their actual augmentation maps. Admit all differential and chain-map equations on the finite generators of the actual source terms; omitted degrees are zero. Admit a cycle by its kernel membership, not by a chosen representative of a quotient. Ordinary cochain comparison by index reversal retains degree and sign conventions.

On finite free terms, extend scalars degreewise along the admitted coefficient map, applying the actual extension functor to every differential and component map. Preserve the selected extended terms, differentials and comparison maps. Do not compute homology first and extend the resulting modules instead. Use a bounded projective/flat model with an actual comparison to the resolved object when claiming a derived extension; ordinary extension of an arbitrary nonfree complex has no such guarantee.

The independent fixture exercises nonfree integral terms, distinct cochain maps and their induced quotient maps, composition, a supplied homotopy and non-flat degreewise extension. Reject a noncommuting component family, a nonzero differential composite, and a noncycle at mathematical admission. Reuse the native module restriction and quotient descent rather than a separate homology-map evaluator or a reconstruction of a new equal-looking quotient.

Co-develop the native signed cone and its actual component maps with the
finite-free and presented biproduct and arrow calculus of Modules@0–1.
The [cone/resolution control](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/complex-cones-v0.cas)
distinguishes the off-diagonal component from the signed shifted
differential, verifies the selected augmentation on an actual nonzero
class, and extends the chosen free model along ℤ→𝔽₂. Admit a free
resolution only when all selected terms are free on the admitted domain
and the augmentation induces the required isomorphisms in every degree;
reject the identity on the nonfree degree-zero ℤ/2 complex and the zero
augmentation of the free two-term doubling complex independently. Acyclic
presented cones need not be contractible; do not use their acyclicity to
supply an ordinary chain equivalence, a contraction or an inverse map;
reject the proposed contraction of the exact augmentation cone in the
independent noncontractible-acyclic-complex.cas control.
The cone, shift and augmentation accessors use the retained actual
biproduct/complex constructions rather than separate computational ports.
