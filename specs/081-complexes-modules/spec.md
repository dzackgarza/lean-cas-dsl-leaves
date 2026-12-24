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
| @0 | Homological complexes have C_n and d_n:C_n→C_{n−1}, d_{n−1}d_n=0; cohomological complexes have C^n and d^n:C^n→C^{n+1}, d^{n+1}d^n=0. Maps commute degreewise; homotopies have degree +1 (chain) or −1 (cochain), f−g=dh+hd. The index-reversal functor C^n=C_{−n} transports each differential, component and homotopy with inverse reindexing. For cochain shift C[1]^n=C^{n+1}, d_{C[1]}=−d_C; its transported chain convention is C[1]_n=C_{n−1}, d_{C[1]}=−d_C. Compute actual identity, composition, direct sums, shift and reindexing comparisons. | Mathlib ChainComplex/CochainComplex; LeanCategories/Modules/ChainComplexModel.lean. |
| @0 | Compute cycles Z_n=ker(d_n), boundaries B_n=im(d_{n+1}), unique factor j:B_n→Z_n over C_n by d²=0, actual quotient H_n=coker(j), and induced maps by restriction/descent between selected source and target homology constructions. Preserve quotient equation, identities, composition, and equality on homotopic maps. Exactness means j is invertible with actual inverse and both laws, equivalently equality of the subobject classes, not chosen representatives. Cohomological indices use Z^n=ker d^n and B^n=im d^{n−1}. | Arrows/Quotients(Mod_R); actual homology functor. |
| @0 | Bounded finite free tensor complex has degree n the direct sum over i+j=n and differential d⊗id+(-1)^i id⊗d on degree i. For cochain Hom, degree n comprises maps C^i→D^{i+n} (product over i), differential δ(f)=d_D f−(-1)^n f d_C. For selected cochain f:C→D, Cone(f)^n=D^n⊕C^{n+1}, differential (y,x)↦(d_D y+f^{n+1}x,−d_C x), inclusion D→Cone(f), projection Cone(f)→C[1], actual biproduct maps. Its triangle is in the homotopy category, with declared comparison into the derived category. A free resolution is an augmented chain complex in nonnegative degrees with free terms and augmentation quasi-isomorphic to M[0] (cochain model in nonpositive degrees); it need not be bounded or finite free. The initial bounded finite-free resolution domain is a restriction, not the definition. For requested finite ranges of Tor/Ext retain enough actual free/projective resolution terms, including adjacent differential for homology; use a projective resolution for Ext via Hom and a flat/projective resolution for Tor via tensor with the other argument. For arbitrary complexes require the appropriate K-projective/K-flat comparison. Preserve augmentation, syzygies and comparison maps; the original full #7/#9 workloads remain Modules@2. | FOUNDATIONS stable enhancement and relative tensor; ChainComplexModel/StableEnhancement; explicit sign and indexing comparisons. |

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
