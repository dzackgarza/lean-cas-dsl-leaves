# integral lattice — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** lattices.cas A0–A3, B0 lattices.rank.e8, actual carrier/form, rank and finite cardinal comparison. Requires Modules@0, BilWForm@0.

**Selected computation.** Use Sage IntegralLattice(G) or named root construction with the specified Gram sign and actual basis; the formal data determine the named Gram, not the engine's default sign. Compute actual module rank and pairing by the native lattice/module methods. Reuse the existing sage_modules.py and sage_discriminant.py relevant native computations, not their hard-coded root-order shortcuts. [Sage IntegralLattice manual](https://doc.sagemath.org/html/en/reference/modules/sage/modules/free_quadratic_module_integer_symmetric.html) gives native lattice and basis operations.

## Version 1

**Required use and dependencies.** lattices.cas A_n dual/discriminant order, actual inclusions and quotient, B0 formed continuation. Requires BilWForm@1 and integral module/quotient interfaces.

**Selected computation.** Native IntegralLattice.dual_lattice(), discriminant_group(), Gram matrices and integer Smith transforms supply the dual and quotient comparison. Retain actual inclusions into rationalization and projection to discriminant group; Sage torsion quadratic module has its own convention (value Q/Z or Q/2Z), so retain the formal comparison instead of confusing b and q. Existing Sage Extensions [lattices.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/lattices.py) discriminant() and formed-discriminant implementation supply actual map data. An elementary-divisor order alone does not implement the interface.

## Version 2

**Required use and dependencies.** #8 exact source lattice interfaces, literature fixtures, Dawes/Sterk, original research_workflows.sage: U(3) isometry, fixed/anti-fixed pair, actual glue and discriminant action, primitive embeddings, cusp line/plane orbits and stabilizers, 75 invariant-lattice and 128 definite-class constructions. Depends on ordinary integral Modules@1 and its quotient/subobject interfaces (Modules@2 extends polynomial presentations/derived consumers, neither is needed for this integral glue or action), BilinModule@2, Arrows/Subobjects(Groups)@1 and the actual finite discriminant module/form interfaces.

**Selected computation.** Use Sage Extensions existing lattice objects, lattice_morphisms.py and lattice_centralizers.py for actual embeddings, isotropic reductions, stabilizer(), discriminant_point_stabilizer/orbit, and restriction maps; use lattices.py is_isometric_to(), discriminant(), orthogonal_group(), stable_orthogonal_group(), stable_positive_orthogonal_group(), overlattice() and the actual orbit constructions. Inspect their [lattice engine selection](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/lattice_engines.py), which already bridges to Oscar primitive_embeddings and finite-form isometry groups and the indefinite port. Do not replace this working stack with a new abstract lattice implementation. Native Sage IntegralLatticeGluing(...,return_embeddings=True) explicitly returns embeddings and is useful for selected gluings; its native orthogonal_group without generators is limited to positive definite lattices (sign reverse for negative definite). Hecke/Oscar supply primitive embeddings, genus and finite discriminant operations; the existing [indefinite port](https://github.com/dzackgarza/sage-indefinite-port/tree/84555a89de862f20ecd46a989f1a443f0dcb306d/src/sage_indefinite_port/indefinite) supplies actual indefinite isometry/orbit algorithms with explicit applicability. Use those existing ports and the existing research catalogue for named classes; do not infer full indefinite O from a genus test or finite norm-shell enumeration. For target-specific primitive embeddings the existing lattice_engines.py explicitly notes Oscar's representative is not automatically transported to the original target; require the actual isometry comparison. The original source's conjectural surjectivities and false sign/degeneracy assertions must be corrected from the specified research results, not enforced as backend expectations. Source: [lattice_spec](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec), [research_workflows.sage](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/research_workflows.sage), [cas-dsl#8](https://github.com/dzackgarza/cas-dsl/issues/8).

## Selected gluing admission and comparison

The preamble's [glue correction](https://github.com/dzackgarza/research/commit/d2aa1a9c47fc7a2f59b962c6fe8680650d8ea0a6)
requires actual elements of the selected discriminant group, and the
[owned form/cokernel work](https://github.com/dzackgarza/research/commit/c38e007f2f5240df5e78ffdf671b6841710ea073)
preserved the carrier/value distinction. Use Sage's documented
`IntegralLatticeGluing([L], glue, return_embeddings=True)` or the
existing Sage Extensions map-returning pullback; the glue elements
must belong to the actual native discriminant module. Native gluing
constructs an integral overlattice; the requested even classification
must establish quadratic isotropy before the call. Oscar/Hecke
[discriminant_group](https://docs.oscar-system.org/stable/Hecke/manual/quad_forms/discriminant_group/)
explicitly distinguishes Q/ℤ bilinear values and Q/2ℤ quadratic values
for even lattices; retain that comparison when converting. The existing
Sage realization already provides rational ambient lifts and native
lattice sum/dual operations; use these with the ordinary subgroup
and quotient maps rather than reconstructing an overlattice from its index.

For the independent U(2) control, L# is generated by e/2,f/2.
The preimage of H is generated by e/2,f; pairing integrality with
e/2 forces the coefficient of f/2 to be even, so H^⊥=H and
the preimage is self-dual. In general x in L# pairs integrally
with π⁻¹(H) exactly when π(x) is in H^⊥. The restricted π therefore
identifies L_H#/L_H with H^⊥/H and preserves the descended form
(Nikulin 1980, Proposition 1.4.1). For diag(2,2), the nonzero
class of (e+f)/2 has norm 1: it has zero bilinear self-pairing
modulo ℤ but nonzero quadratic value modulo 2ℤ; adjoining it
gives an odd lattice. Neither an order-two subgroup nor its zero
bilinear restriction proves evenness. A native Sage probe on these exact
inputs confirmed that `T(vector(QQ,[1/2,0])).q()` is zero for
U(2), and `IntegralLatticeGluing([U],[[x]],return_embeddings=True)`
returns Gram [[0,1],[1,0]] and embedding matrix diag(2,1).
On diag(2,2), `D(vector(QQ,[1/2,1/2])).q()` is 1, yet the same
native gluing call succeeds with a basis containing (e+f)/2.
Thus native successful construction is demonstrably insufficient for
admission as an even overlattice. No parity condition may be
recovered from self-pairing modulo ℤ alone.

## Comparative selection: lattice computations and actual embedding data

The elementary lattice cases and the original research consumers require different algorithms. Compare the native output with the particular demanded result: a discriminant group with pairing and projection, a definite integral isometry with its matrix, an embedding into the *specified* target, the discriminant action and its actual image, or an arithmetic orbit/stabilizer. The latter is not implied by knowing a genus or abstract automorphism group.

| Candidate | Native operations and actual applicability |
| --- | --- |
| SageMath / passagemath | [Integer symmetric lattices](https://doc.sagemath.org/html/en/reference/modules/sage/modules/free_quadratic_module_integer_symmetric.html): actual basis and Gram matrix, dual_lattice, discriminant_group, definite isometry/group computations and IntegralLatticeGluing with returned embeddings. [Torsion quadratic module](https://doc.sagemath.org/html/en/reference/modules/sage/modules/torsion_quadratic_module.html) retains the pairing. For definite lattices use the positive form (and sign reversal where appropriate); these are not a general indefinite arithmetic group enumeration. |
| Existing Sage Extensions | [Lattice engine adapter at 576a2f3f](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/lattice_engines.py#L1250-L1510) already delegates definite isometry, finite discriminant form group, centralizer image and primitive embedding operations with selected comparison data. Its [indefinite isometry decision](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/lattice_engines.py#L1510-L1582) distinguishes a verdict on the admitted spinor-genus domain from an actual integral isometry witness. Use the existing lattice_morphisms, lattice_centralizers and form/subquotient constructions rather than rebuilding that domain split and all its maps. The actual isometry and selected induced action remain required outputs. |
| Oscar / Hecke / GAP | [discriminant_group(ZZLat)](https://docs.oscar-system.org/stable/Hecke/manual/quad_forms/discriminant_group/) returns TorQuadModule with the bilinear and (even lattice) quadratic pairing; [lattices with isometry](https://docs.oscar-system.org/stable/NumberTheory/QuadFormAndIsom/latwithisom/) supplies discriminant_representation and image_centralizer_in_Oq, with actual homomorphisms and stated hypotheses (in particular the even hermitian Miranda–Morrison domain). [primitive_embeddings](https://docs.oscar-system.org/stable/NumberTheory/QuadFormAndIsom/primembed/) returns genus representatives and embedded sublattices with selectable orbit equivalences; the manual warns that genus representatives need not be the requested target. Require the comparison into the specified target, not just an isometric class or existence answer. These operations justify the existing Oscar adapter, and retaining native Oscar/GAP map objects where provided. |
| sage-indefinite-port | The existing [indefinite computation package](https://github.com/dzackgarza/sage-indefinite-port/tree/84555a89de862f20ecd46a989f1a443f0dcb306d/src/sage_indefinite_port/indefinite) supplies specialized algorithms for the admitted indefinite domains; use the existing Sage Extensions routing of these algorithms and actual maps. An available definite algorithm or an indefinite isometry decision alone is not an orbit enumeration. |
| PARI/GP | [qfauto, qfisom, matsnf and integer normal forms](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Vectors__matrices__linear_algebra_and_sets.html) are real native alternatives for definite quadratic-form isometries and integer matrix operations. PARI also supplies number-theoretic arithmetic. The form and all required lattice/discriminant/embedding maps still need the chosen high-level presentation; the existing Sage realization already accesses native arithmetic. |
| FLINT, fpylll/fplll, Sagebrush, SymPy/Symox, Symplex | Exact matrix kernels, reduction/LLL, normal forms, and in particular Smith transforms from the relevant matrix libraries (see Modules comparison) can realize coordinate parts of a lattice computation. LLL reduction or a Smith diagonal does not solve integral isometry, classify primitive embeddings, or provide arithmetic stabilizers. Sagebrush has real matrix and number-field routines; Symox and Symplex have exact matrix decompositions. None of the inspected interfaces establishes a cheaper complete realization of these required lattice/embedding/induced-action pipelines. |
| Magma and other standalone CASs | The original research includes Magma-style arithmetic lattice algorithms, and the existing indefinite port reuses concrete algorithms rather than inventing a lattice classifier. [Magma handbook](https://magma.maths.usyd.edu.au/magma/handbook/) is a relevant source for definite lattices, forms and groups. Its existence is not evidence of an available licensed provider with all the selected comparison maps in this project. Macaulay2, Singular, Catlab and CAP address other geometric or categorical constructions; their matrix/presentation algorithms do not replace the specialized arithmetic lattice algorithms. |

**Decision by required operation.** For @0/1 retain the actual existing Sage-family lattice/submodule/quotient constructions, preserving the discriminant projection and pairing convention. For @2 select the existing Sage Extensions operations and their already integrated native Sage, Oscar/Hecke/GAP and indefinite-port implementations on the domains for which they are defined. This is not a single global "indefinite backend" selection. For finite-form group and primitive-embedding computations the actual Oscar adapter has specific native algorithms; keep those. For arithmetic orbit calculations the actual subgroup, action, stabilizer and representative conditions of #8 determine the algorithm; a finite discriminant group cannot replace the full arithmetic group without the appropriate image/kernel and orbit comparison. The source also identifies performance comparisons owed for a spinor-genus regime; do not claim those comparisons have been made. This decision is about reusing the concrete already implemented map pipeline, not measured speed or completeness of every #8 domain.


The primitive-reduction domain reuses the existing
[IsotropicReductions projection and inclusion](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/lattices.py#L12939-L13150).
Its native projection composes the actual presentation quotient with the
selected normalization. The historical [frame regression](https://github.com/dzackgarza/research/commit/6c806990c32a4939ed89b54f882e32e176c0c60a)
permits changing lifts by a relation without changing the reduced
mathematics. The [hyperbolic splitting change](https://github.com/dzackgarza/research/commit/642cab124c69408d90a197034a9270d679f7400a)
requires an even ambient and divisibility one; U(2) shows why this cannot
be a prerequisite for primitive reduction. Reuse the native quotient
and normalization projection, not the frame as the identity of the
quotient or the primitive-span constructor on arbitrary relations.
The literal nonprimitive formed quotient and exact native integer
probe are in [BilinModule research](../032-bilin-module/research.md#version-2).


For nonmaximal glue, use the existing native ambient dual and inclusion
maps followed by the selected discriminant projection, factor through
H^⊥ and descend modulo H using the ordinary quotient API. The
[formal kernel/range results](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Lattices/Valued/OverlatticeDiscriminant.lean)
are not yet the actual quotient isomorphism; establish that map and its
inverse at the formal owner. The [independent nonmaximal control and native
probe](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/research.md#nonmaximal-glue-and-selected-discriminant-action)
show why comparing only orders or maximal glue is insufficient. The existing
Sage gluing result returns the inclusion with the native ambient frame;
no new lattice basis algorithm is necessary. Restrict the supplied rational
extension to the selected pullback only after checking the actual subgroup
action. Preserve the same embeddings when descending the isometry; reuse
the native linear and quotient map composition, not a separate glue-action
registry.
