# Chain complexes of modules — implementation research

## Version 0

Sage [ChainComplex](https://doc.sagemath.org/html/en/reference/homology/sage/homology/chain_complex.html) and [ChainComplexMorphism](https://doc.sagemath.org/html/en/reference/homology/sage/homology/chain_complex_morphism.html) expose degree matrices, maps, homology and dual operations. Use the existing Sage Extensions [cochain complexes](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/modules/cochain_complexes.py) and selected module kernel/image/quotient maps to retain the actual homology quotient and induced maps. Macaulay2 maps of chain complexes, cones and resolutions, Oscar homological algebra and CAP complexes offer genuine competing native implementations; the existing presentation maps already cover the constituent bounded field/integral operations (see Modules research). Direct exact matrix engines supply coordinate arithmetic, not the derived comparison. The tensor differential squares to zero by cancellation of the mixed terms; bounded finite free resolutions compute the derived tensor on their actual admitted domain.

**Actual native map path.** [cochain complex implementation](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/cochain_complexes.py) has CochainComplexes(R), from_family(pieces,differentials), differential_component(degree), cycles(degree), boundaries(degree), cohomology(degree), cycle_representative and class_of_cycle. The latter two retain the actual reduced-complex comparison and the quotient projection, not only a homology rank. The chain convention C_n corresponds to cochain C^(-n), with the explicitly selected comparison of differentials and maps. Native [Macaulay2 chain-complex maps](https://macaulay2.com/doc/Macaulay2-1.23/share/doc/Macaulay2/Macaulay2Doc/html/_maps_spbetween_spchain_spcomplexes.html) supply cone and resolution maps; [Oscar ComplexOfMorphisms](https://docs.oscar-system.org/v1.4/CommutativeAlgebra/homological_algebra/) provides native complexes and homology. For a selected finite free complex, use the maintained cochain maps and module kernels/cokernels; reuse Sage's native chain tensor and signed shift; construct the cone using the existing module biproduct, component maps and signed differential, or a native map-returning cone when the selected maps are available. The formal source [ChainComplexModel.lean](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/ChainComplexModel.lean) provides the reversed ℤ-indexed cochain model and the actual cochain augmentation, including its distinguished triangle. Its introductory caveat about missing reversal predates those definitions; no computational registration follows from the formal theorem. The existing [cochain source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_cochain_complexes.sage) and [integer grading source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_integer_graded_cochain_complexes.sage) are concrete demands. Tor/Ext use the selected resolution's actual maps; no arbitrary derived-category decision is promised.

[Oscar's complex interface](https://docs.oscar-system.org/stable/CommutativeAlgebra/ModulesOverMultivariateRings/complexes/) supplies tensor and Hom constructions on actual complexes, including the separate Hom construction reversing the direction of the differentials. For a complex morphism use its actual component maps, and when the Hom direction is reversed retain the chosen chain/cochain comparison. Its homology returns a subquotient in the selected module interface, not just dimensions. This strengthens the polynomial-presentation alternative in [module research](../025-modules-r/research.md). For the initial selected integral/free domain the existing Sage Extensions differential and presentation maps compose directly; for an Oscar-owned polynomial complex use its native complex maps rather than recreating its matrices in another backend.

### Actual selected induced maps and non-flat extension

The historical [cochain-map law separation](https://github.com/dzackgarza/research/commit/b4cd200a7c), [cycle framing correction](https://github.com/dzackgarza/research/commit/5c63c0b817), and [categorical arrow admission](https://github.com/dzackgarza/research/commit/748fbc72c7) identify three different failures: law validation must not depend on a host morphism class; a cycle module may itself be presented, so a lifted quotient point need not be free-cover coordinates; and equal carrier representations do not select the actual arrow. In the pinned Sage Extensions source above, `_cohomology_along` factors the boundary inclusion through the cycle inclusion and calls `ModulesWithChosenFinitePresentation` with the retained cycles, boundaries, and comparison maps. `CochainMor` constructs degree components and composes them. Use these actual native maps for free **and presented** integral terms; the native Sage `ChainComplexMorphism` matrix API alone is not a presentation of maps between torsion modules. Sage's [induced homology morphism](https://doc.sagemath.org/html/en/reference/homology/sage/homology/homology_morphism.html) is for simplicial maps over a field, not a general integral cochain-map solver. Its [ChainHomotopy](https://doc.sagemath.org/html/en/reference/homology/sage/homology/chain_homotopy.html) does provide the finite-free matrix homotopy check.

For a cochain map f:C→D, f maps cycles to cycles and boundaries to boundaries by the commuting differential equation. Factor fⁿ through the actual target cycle inclusion, then compose with the actual target quotient projection. That composite annihilates the source boundary inclusion and so has a unique factor through the selected source quotient. The quotient equation and epimorphism give identity and composition; if f−g=d_D h+h d_C, their restrictions on cycles differ by a boundary, so the factors agree. In a reduced model use the retained section and retraction to transport this same map. This is the existing module factor/descent calculus, not an independent algorithm for homology groups or a declaration that every native homology routine returns maps.

For degreewise extension use the already selected module extension on each term and map; preservation of composition and zero gives the differential law. Native [Sage tensor complexes](https://doc.sagemath.org/html/en/reference/homology/sage/homology/chain_complex.html#sage.homology.chain_complex.ChainComplex_class.tensor) use the total direct sum and signed differential on finite free terms; do not infer a derived comparison from the matrix tensor alone. Weibel, *An Introduction to Homological Algebra*, §2.7 and §5.7, and the research [resolution correction](https://github.com/dzackgarza/research/commit/3295605f2e) distinguish projective resolutions from relative exact resolutions whose terms may not be projective. The bounded free model is sufficient for derived extension only with its actual quasi-isomorphism. No second tensor, cycle-coordinate or homology-map engine is needed.

The index reversal C^n=C_{−n} sends d_n to d^{−n} and sends the chain homotopy of degree +1 to cochain degree −1. Its inverse is the same index reversal. For cochains the shift C[1]^n=C^{n+1} uses −d; under reversal this becomes C[1]_n=C_{n−1} with −d. The cone of f:C→D has terms D^n⊕C^{n+1}, with differential (y,x)↦(d_D y+f x,−d_C x); its square is zero by d_D f=f d_C, and inclusion/projection are the actual biproduct maps. Hom degree n maps C^i→D^{i+n} with δ(f)=d_D f−(−1)^n f d_C; signed tensor differential uses the first factor's degree. Use the actual kernel/image factor and quotient for homology rather than native equality of representatives.

A general free resolution is an augmented complex with free terms and quasi-isomorphism to the object in degree zero. Bounded finite free is the admitted special case here; the proof in Modules@2 research distinguishes the general unbounded possibility and adequate finite observations. Do not treat a finite number of computed terms as a bounded resolution. For a requested degree keep adjacent maps and augmentation. Tensor/Hom compute derived functors only with the adequate flat/projective (or K-flat/K-projective) model and the actual comparison. No arbitrary polynomial-complex domain is added to @0.

### Cone and resolution realization

Use the existing selected module biproduct and component maps to realize
the canonical block differential, signed shift and triangle arrows; this
is a composition of the admitted native operations, not a second
homology or derived-category engine. Sage's
[ChainComplex.shift](https://doc.sagemath.org/html/en/reference/homology/sage/homology/chain_complex.html)
implements the degree translation with the sign, and its finite-free
matrix complexes supply the block differential and homology. On the
installed SageMath 11.0.beta5, the selected doubling-to-quadrupling
ChainComplexMorphism exposes no cone-named method; the signed shift
has differential −2 in degree −1 and native matrices (1,−2)^t,(4,2)
give homology 0,0,ℤ/2. The actual reduced free model has dimension one
in each of degrees −1 and 0 over 𝔽₂. This checks the matrix primitives,
not the public cone or the presented-module adapter.
[Macaulay2 cone(ChainComplexMap)](https://www.macaulay2.com/doc/Macaulay2-1.24.11/share/doc/Macaulay2/Macaulay2Doc/html/_cone_lp__Chain__Complex__Map_rp.html)
constructs an actual cone of a chain map; the documented
[resolution-map lift](https://macaulay2.com/doc/Macaulay2-1.23/share/doc/Macaulay2/Macaulay2Doc/html/_maps_spbetween_spchain_spcomplexes.html)
exposes its components. Oscar's native complex interface above is a
further alternative on polynomial presentations. Neither a native cone
object alone nor the listed homology groups establishes the retained
inclusion and projection. For the initial integral domain, compose the
existing presentation maps (including the nonfree augmentation target);
use the native matrix block operations on free terms and actual native
biproduct maps on presented ones. For later polynomial complexes use
native map-returning operations after checking the degree convention.

The independent [kernel oracle](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/research.md#signed-cones-and-actual-free-augmentations)
proves the sign-sensitive equations and the exact but noncontractible
augmentation cone. Acyclicity is the condition for a quasi-isomorphism's
cone (not a chain homotopy inverse). The actual augmentation in
[ChainComplexModel](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/ChainComplexModel.lean)
and triangle in
[StableEnhancement](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/StableEnhancement.lean)
supply the formal model, not a leaf-computed proof. Check term freeness
and the actual induced augmentation isomorphism separately before
admitting the resolution. The bounded free comparison justifies the
derived extension; it does not license replacing every exact presented
complex by a contractible one.
